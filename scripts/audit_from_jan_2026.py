from __future__ import annotations

"""Frozen-origin historical forward test: pretend the decision date is 2026-01-01.

All indicator history before 2026 is warm-up only. Each ETF strategy starts
flat at the first available 2026 session. Signals at close execute next open.
No costs, taxes, slippage, dividends or cash interest.
"""
from pathlib import Path
import pandas as pd

from predictorchatgpt.data_quality import eligible_price_paths
from backtest_kama_cloud_red_contraction_tranches import build_signals
from compare_exit_policies import add_exit_features, simulate_exit_policy

CUTOFF = "2026-01-01"
POLICIES = ("full_red", "half_then_confirm", "25_25_50")
LABELS = {
    "full_red": "Uscita totale al primo rosso",
    "half_then_confirm": "50% al primo rosso + saldo dopo 3 sedute rosse",
    "25_25_50": "25% + 25% + saldo su pendenza/accelerazione",
}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    prices = root / "data/prices/predictor"
    coverage = root / "data/sources/predictor/data_coverage.csv"
    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)

    paths = eligible_price_paths(prices, coverage)
    all_stats, all_events = [], []
    exclusions = []
    for path in paths:
        ticker = path.stem.replace("_", ".")
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        if not {"Open", "High", "Low", "Close"}.issubset(frame.columns):
            exclusions.append({"ticker": ticker, "reason": "OHLC columns missing"})
            continue
        frame = frame.sort_index()
        frame = frame.loc[frame.index <= pd.Timestamp.now().normalize()]
        base = build_signals(frame)
        if base.empty:
            exclusions.append({"ticker": ticker, "reason": "less than 260 usable bars"})
            continue
        signals = add_exit_features(frame, base)
        if not (signals.index >= pd.Timestamp(CUTOFF)).any():
            exclusions.append({"ticker": ticker, "reason": "no observations after cutoff"})
            continue
        for policy in POLICIES:
            stats, events = simulate_exit_policy(
                signals, ticker, policy, start_date=CUTOFF
            )
            if stats:
                all_stats.append(stats)
            if not events.empty:
                all_events.append(events)

    detail = pd.DataFrame(all_stats)
    events = pd.concat(all_events, ignore_index=True) if all_events else pd.DataFrame()
    detail.to_csv(reports / "kama_cloud_jan2026_by_etf.csv", index=False)
    events.to_csv(reports / "kama_cloud_jan2026_events.csv", index=False)
    pd.DataFrame(exclusions).to_csv(reports / "kama_cloud_jan2026_exclusions.csv", index=False)

    if detail.empty:
        raise SystemExit("No ETF produced a valid 2026 forward-test result.")
    summary = (detail.groupby("policy", as_index=False)
        .agg(etfs=("ticker", "nunique"), mean_cagr=("cagr", "mean"),
             median_cagr=("cagr", "median"), mean_total_return=("total_return", "mean"),
             median_total_return=("total_return", "median"),
             mean_max_drawdown=("max_drawdown", "mean"),
             median_max_drawdown=("max_drawdown", "median"),
             mean_exposure=("exposure", "mean"),
             mean_transactions=("transactions", "mean")))
    summary.to_csv(reports / "kama_cloud_jan2026_summary.csv", index=False)

    lines = [
        "# KAMA Cloud Elastic 2.0 — audit con origine 01/01/2026", "",
        "**Protocollo:** simulazione come se la data decisionale fosse il 01/01/2026. "
        "Tutti i prezzi fino al 31/12/2025 sono usati esclusivamente per il warm-up "
        "delle 19 KAMA. Ogni strategia parte con posizione zero alla prima seduta "
        "disponibile del 2026. Nessun segnale usa barre successive alla propria data.", "",
        f"ETF analizzati: **{detail.ticker.nunique()}**. "
        f"Periodo osservato: **{detail.start_date.min()} – {detail.end_date.max()}**. "
        f"Esclusioni aggiuntive: **{len(exclusions)}**.", "",
        "**Lettura:** rendimento e CAGR sono medie equal-weight dei singoli ETF, "
        "non il rendimento di un portafoglio. Le tre politiche condividono gli ingressi "
        "KAMA Cloud Elastic 2.0; cambia soltanto l'uscita.", "",
        "| Uscita | ETF | CAGR medio | CAGR mediano | Rendimento medio | DD medio | Esposizione | Operazioni medie |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in summary.itertuples(index=False):
        lines.append(
            f"| {LABELS[r.policy]} | {r.etfs} | {r.mean_cagr:.2%} | "
            f"{r.median_cagr:.2%} | {r.mean_total_return:.2%} | "
            f"{r.mean_max_drawdown:.2%} | {r.mean_exposure:.2%} | "
            f"{r.mean_transactions:.1f} |"
        )
    lines += ["", "## Risultati per ETF", "",
        "| ETF | Inizio | Fine | Uscita | Rendimento | CAGR | Drawdown | Esposizione | Operazioni |",
        "|---|---|---|---|---:|---:|---:|---:|---:|"]
    for r in detail.sort_values(["ticker", "policy"]).itertuples(index=False):
        lines.append(
            f"| {r.ticker} | {r.start_date} | {r.end_date} | {LABELS[r.policy]} | "
            f"{r.total_return:.2%} | {r.cagr:.2%} | {r.max_drawdown:.2%} | "
            f"{r.exposure:.2%} | {r.transactions} |"
        )
    lines += ["", "## Limiti", "",
        "- Dati di prezzo disponibili fino all'ultima seduta presente nel repository; "
        "il test non presume di conoscere in anticipo gli esiti futuri.",
        "- Segnale alla chiusura ed esecuzione all'apertura successiva.",
        "- Nessun costo, spread, imposta, dividendo o interesse sulla liquidità.",
        "- Le medie tra ETF non costituiscono un portafoglio investibile.",
        "- L'universo è quello attuale eleggibile nel registro dati: possibile survivorship bias.",
        "- Il test usa prezzi storici attuali del repository, che possono essere stati "
        "rettificati successivamente dal provider; non è un archivio point-in-time.",
        "- È un test retrospettivo con regole congelate, non una validazione prospettica indipendente.",
        ""]
    (reports / "KAMA_CLOUD_JAN2026_AUDIT.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
