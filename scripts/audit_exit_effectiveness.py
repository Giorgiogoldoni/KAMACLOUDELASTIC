from __future__ import annotations

"""Exit-effectiveness audit for KAMA Cloud Elastic 2.0.

Uses the canonical two_25 entry model. It measures realized exit P&L against
weighted average cost and the underlying ETF's 5/10/20-session return after
the execution open. Forward returns are diagnostic, not counterfactual
portfolio returns.
"""
from pathlib import Path
import numpy as np
import pandas as pd

from predictorchatgpt.data_quality import eligible_price_paths
from backtest_kama_cloud_red_contraction_tranches import build_signals, simulate


def main():
    root = Path(__file__).resolve().parents[1]
    prices = root / "data/prices/predictor"
    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    paths = eligible_price_paths(prices, root / "data/sources/predictor/data_coverage.csv")
    details = []

    for path in paths:
        ticker = path.stem.replace("_", ".")
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        if not {"Open", "High", "Low", "Close"}.issubset(frame.columns):
            continue
        signals = build_signals(frame)
        if signals.empty:
            continue
        _, events = simulate(signals, ticker, 2)
        if events.empty:
            continue
        index_map = {pd.Timestamp(d): i for i, d in enumerate(signals.index)}
        units, avg_cost = 0.0, 0.0
        for event in events.itertuples(index=False):
            old, new = float(event.old_position), float(event.new_position)
            px = float(event.execution_open)
            delta = new - old
            if delta > 0:
                add_units = delta / px
                avg_cost = ((units * avg_cost) + (add_units * px)) / (units + add_units)
                units += add_units
                continue
            if delta >= 0 or units <= 0:
                continue
            sold_fraction = min(1.0, (old - new) / old) if old > 0 else 0.0
            sold_units = units * sold_fraction
            pnl_points = sold_units * (px - avg_cost) * 100.0
            execution_date = pd.Timestamp(event.execution_date)
            loc = index_map.get(execution_date)
            forward = {}
            for horizon in (5, 10, 20):
                target = None if loc is None else loc + horizon - 1
                forward[horizon] = (
                    float((signals.iloc[target].close / px - 1.0) * 100.0)
                    if target is not None and target < len(signals) else np.nan
                )
            details.append({
                "ticker": ticker,
                "signal_date": pd.Timestamp(event.signal_date).date().isoformat(),
                "execution_date": execution_date.date().isoformat(),
                "exit_type": str(event.reason),
                "position_before_pct": old * 100.0,
                "position_after_pct": new * 100.0,
                "execution_open": px,
                "average_cost": avg_cost,
                "exit_return_pct": (px / avg_cost - 1.0) * 100.0 if avg_cost else np.nan,
                "realized_pnl_initial_capital_pp": pnl_points,
                "underlying_forward_5s_pct": forward[5],
                "underlying_forward_10s_pct": forward[10],
                "underlying_forward_20s_pct": forward[20],
            })
            units -= sold_units
            if units < 1e-12:
                units, avg_cost = 0.0, 0.0

    detail = pd.DataFrame(details)
    detail_path = reports / "kama_cloud_exit_effectiveness.csv"
    detail.to_csv(detail_path, index=False)
    if detail.empty:
        summary_text = "No sell events were generated for the eligible ETF universe."
    else:
        def stats(group):
            row = {
                "sell_events": len(group),
                "profitable_exits_pct": float((group.exit_return_pct > 0).mean() * 100.0),
                "mean_exit_return_pct": float(group.exit_return_pct.mean()),
                "realized_pnl_initial_capital_pp": float(group.realized_pnl_initial_capital_pp.sum()),
            }
            for h in (5, 10, 20):
                col = f"underlying_forward_{h}s_pct"
                valid = group[col].dropna()
                row[f"n_forward_{h}s"] = len(valid)
                row[f"mean_forward_{h}s_pct"] = float(valid.mean()) if len(valid) else np.nan
                row[f"positive_forward_{h}s_pct"] = float((valid > 0).mean() * 100.0) if len(valid) else np.nan
            return pd.Series(row)
        by_type = detail.groupby("exit_type", sort=False).apply(stats, include_groups=False)
        overall = stats(detail)
        lines = [
            "# KAMA CLOUD ELASTIC 2.0 — audit delle uscite",
            "",
            "Universo eleggibile del repository, variante ingressi two_25. Prezzi OHLC; segnale alla chiusura ed esecuzione all'apertura successiva.",
            "",
            "## Risultato complessivo",
            "",
            f"- Vendite analizzate: **{int(overall['sell_events'])}**.",
            f"- Uscite in utile rispetto al costo medio: **{overall['profitable_exits_pct']:.1f}%**.",
            f"- Rendimento medio delle quantità vendute rispetto al costo medio: **{overall['mean_exit_return_pct']:.2f}%**.",
            f"- P&L realizzato cumulato: **{overall['realized_pnl_initial_capital_pp']:.2f} punti percentuali del capitale iniziale**.",
            "",
            "## Rendimento dell'ETF dopo l'esecuzione della vendita",
            "",
            "| Orizzonte | Vendite con dato | Rendimento medio sottostante | Vendite seguite da rialzo |",
            "|---|---:|---:|---:|",
        ]
        for h in (5, 10, 20):
            lines.append(
                f"| {h} sedute | {int(overall[f'n_forward_{h}s'])} | "
                f"{overall[f'mean_forward_{h}s_pct']:.2f}% | "
                f"{overall[f'positive_forward_{h}s_pct']:.1f}% |"
            )
        lines += [
            "",
            "## Dettaglio per tipo di uscita",
            "",
            "| Tipo | Vendite | % uscite in utile | Rendimento medio uscita | P&L realizzato (punti capitale) |",
            "|---|---:|---:|---:|---:|",
        ]
        for reason, row in by_type.iterrows():
            lines.append(
                f"| {reason} | {int(row['sell_events'])} | {row['profitable_exits_pct']:.1f}% | "
                f"{row['mean_exit_return_pct']:.2f}% | {row['realized_pnl_initial_capital_pp']:.2f} |"
            )
        lines += [
            "",
            "## Interpretazione e limiti",
            "",
            "Il rendimento successivo alla vendita misura il movimento del sottostante dopo l'esecuzione: non è il rendimento perso dal portafoglio, perché il modello può rientrare nel frattempo. Le finestre 5/10/20 sedute possono sovrapporsi. Il P&L realizzato usa costo medio ponderato, non include costi, fiscalità o dividendi. Questi risultati sono descrittivi in-sample e non certificano la validità futura delle uscite.",
            "",
            "Il CSV allegato contiene ogni vendita, prezzo, costo medio, P&L e rendimenti successivi.",
        ]
        summary_text = "\n".join(lines) + "\n"
    (reports / "KAMA_CLOUD_EXIT_AUDIT.md").write_text(summary_text, encoding="utf-8")
    print(summary_text)


if __name__ == "__main__":
    main()
