from __future__ import annotations

"""Compare three exit policies while keeping KAMA Cloud Elastic 2.0 entries fixed.

Signals at close execute at the next session open. No fees/taxes/slippage.
Variants:
- full_red: current 50% green-contraction reduction, full liquidation at red transition.
- half_then_confirm: sell 50 percentage points at first red transition, remainder after 3 consecutive red closes.
- 25_25_50: sell 25 points at red transition, another 25 after 3 red closes,
  then liquidate remainder only when red breadth is <= -0.80, breadth acceleration
  over 3 sessions <= -0.10 and cloud width is still contracting.
"""

from pathlib import Path
import numpy as np
import pandas as pd

from predictorchatgpt.engine import kama
from predictorchatgpt.data_quality import eligible_price_paths
from backtest_kama_cloud_red_contraction_tranches import build_signals, PERIODS


def add_exit_features(frame: pd.DataFrame, signals: pd.DataFrame) -> pd.DataFrame:
    x = frame.copy()
    x.index = pd.to_datetime(x.index)
    x = x.sort_index()
    close = pd.to_numeric(x["Close"], errors="coerce").reindex(signals.index)
    cloud = pd.DataFrame({p: kama(close, er_window=p) for p in PERIODS}, index=signals.index)
    slopes = np.log(cloud / cloud.shift(5))
    breadth = np.sign(slopes).mean(axis=1)
    width = np.log(cloud.max(axis=1) / cloud.min(axis=1))
    out = signals.copy()
    out["breadth"] = breadth
    out["breadth_accel"] = breadth - breadth.shift(3)
    out["width_falling"] = width < width.shift(1)
    return out


def simulate_exit_policy(s: pd.DataFrame, ticker: str, policy: str, start_date=None):
    position = 0.0
    tranche_count = 0
    phase_active = False
    contraction_sell_used = False
    red_streak = 0
    red_stage1_done = False
    red_stage2_done = False
    returns, positions, events = [], [], []
    dates = list(s.index)
    # Use pre-cutoff bars only to warm up indicators; the holdout portfolio starts flat.
    start_i = max(2, int(s.index.searchsorted(pd.Timestamp(start_date)))) if start_date is not None else 2

    for i in range(start_i, len(s) - 1):
        row = s.iloc[i]
        old = position
        target = position
        reason = None
        colour = int(row.colour)
        red_streak = red_streak + 1 if colour == -1 else 0

        # Preserve the canonical entry logic exactly (two 25% red-contraction tranches
        # and the second 50% on green confirmation).
        if bool(row.green_transition):
            phase_active = False
            tranche_count = 2
            contraction_sell_used = False
            red_stage1_done = False
            red_stage2_done = False
            target, reason = min(1.0, position + 0.5), "green_confirmation_add_50"
        elif bool(row.red_transition):
            phase_active = False
            tranche_count = 0
            contraction_sell_used = False
            red_stage1_done = False
            red_stage2_done = False
            if position > 0:
                if policy == "full_red":
                    target, reason = 0.0, "red_full_exit"
                elif policy == "half_then_confirm":
                    target, reason = max(0.0, position - 0.5), "red_first_50"
                    red_stage1_done = True
                else:
                    target, reason = max(0.0, position - 0.25), "red_first_25"
                    red_stage1_done = True
        else:
            if colour == -1 and bool(row.first_narrow) and position < .5:
                phase_active = True
            if phase_active and colour == -1 and bool(row.narrowing) and tranche_count < 2:
                tranche_count += 1
                target = min(.5, tranche_count * .25)
                reason = f"red_contraction_entry_{tranche_count}_of_2"
                if tranche_count >= 2:
                    phase_active = False

            # Preserve the existing green-cloud contraction partial exit.
            if colour == 1 and bool(row.first_narrow) and position >= 1.0 and not contraction_sell_used:
                target, reason = .5, "green_contraction_sell_50"
                contraction_sell_used = True

            if policy == "half_then_confirm" and red_stage1_done and red_streak >= 3 and position > 0:
                target, reason = 0.0, "red_persistence_exit_50"
                red_stage2_done = True
            elif policy == "25_25_50" and red_stage1_done and not red_stage2_done and red_streak >= 3 and position > 0:
                target, reason = max(0.0, position - 0.25), "red_persistence_exit_25"
                red_stage2_done = True
            elif (policy == "25_25_50" and red_stage2_done and position > 0
                  and float(row.breadth) <= -0.80
                  and float(row.breadth_accel) <= -0.10
                  and bool(row.width_falling)):
                target, reason = 0.0, "red_slope_acceleration_exit_50"

        fill = s.iloc[i + 1]
        fill_price = float(fill.open)
        if reason and target != old:
            events.append({
                "ticker": ticker, "policy": policy,
                "signal_date": pd.Timestamp(dates[i]).date().isoformat(),
                "execution_date": pd.Timestamp(dates[i + 1]).date().isoformat(),
                "reason": reason, "old_position": old, "new_position": target,
                "execution_open": fill_price,
            })
            position = target

        overnight = old * (fill_price / float(row.close) - 1.0)
        intraday = position * (float(fill.close) / fill_price - 1.0)
        returns.append(overnight + intraday)
        positions.append(position)

    if not returns:
        return None, pd.DataFrame(events)
    r = pd.Series(returns, dtype=float)
    equity = (1.0 + r).cumprod()
    years = max((pd.Timestamp(dates[-2]) - pd.Timestamp(dates[start_i])).days, 1) / 365.25
    drawdown = equity / equity.cummax() - 1.0
    stats = {
        "ticker": ticker, "policy": policy, "start_date": pd.Timestamp(dates[start_i]).date().isoformat(),
        "end_date": pd.Timestamp(dates[-2]).date().isoformat(), "total_return": float(equity.iloc[-1] - 1.0),
        "cagr": float(equity.iloc[-1] ** (1.0 / years) - 1.0) if equity.iloc[-1] > 0 else np.nan,
        "max_drawdown": float(drawdown.min()), "exposure": float(np.mean(positions)),
        "transactions": len(events), "observations": len(r),
        "final_position_pct": float(position * 100.0),
    }
    return stats, pd.DataFrame(events)


def main():
    root = Path(__file__).resolve().parents[1]
    prices = root / "data/prices/predictor"
    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    paths = eligible_price_paths(prices, root / "data/sources/predictor/data_coverage.csv")
    policies = ("full_red", "half_then_confirm", "25_25_50")
    labels = {
        "full_red": "Uscita totale al primo rosso",
        "half_then_confirm": "50% al primo rosso + 50% dopo 3 sedute rosse",
        "25_25_50": "25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione",
    }
    all_stats, all_events, oos_stats = [], [], []

    for path in paths:
        ticker = path.stem.replace("_", ".")
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        if not {"Open", "High", "Low", "Close"}.issubset(frame.columns):
            continue
        base = build_signals(frame)
        if base.empty:
            continue
        signals = add_exit_features(frame, base)
        split_idx = int(len(signals) * 0.70)
        split_date = signals.index[split_idx] if split_idx >= 260 and len(signals) - split_idx >= 260 else None
        for policy in policies:
            stats, events = simulate_exit_policy(signals, ticker, policy)
            if stats:
                all_stats.append(stats)
            if split_date is not None:
                holdout_stats, _ = simulate_exit_policy(signals, ticker, policy, start_date=split_date)
                if holdout_stats:
                    oos_stats.append(holdout_stats)
            if not events.empty:
                all_events.append(events)

    detail = pd.DataFrame(all_stats)
    events = pd.concat(all_events, ignore_index=True) if all_events else pd.DataFrame()
    detail.to_csv(reports / "kama_cloud_exit_policy_by_etf.csv", index=False)
    oos = pd.DataFrame(oos_stats)
    oos.to_csv(reports / "kama_cloud_exit_policy_pseudo_oos_by_etf.csv", index=False)
    oos_summary = (oos.groupby("policy", as_index=False)
        .agg(etfs=("ticker", "nunique"), mean_cagr=("cagr", "mean"),
             median_cagr=("cagr", "median"), mean_total_return=("total_return", "mean"),
             mean_max_drawdown=("max_drawdown", "mean"), mean_exposure=("exposure", "mean"),
             mean_transactions=("transactions", "mean")))
    oos_summary.to_csv(reports / "kama_cloud_exit_policy_pseudo_oos_summary.csv", index=False)
    oos_lines = [
        "# KAMA Cloud Elastic 2.0 — holdout cronologico esplorativo", "",
        "Split per ETF: primo 70% delle barre per warm-up, ultimo 30% come test. Il portafoglio test parte da liquidità al cutoff; i dati precedenti servono solo al warm-up degli indicatori. Sono inclusi ETF con almeno 260 barre in entrambi i segmenti.", "",
        "**Avvertenza:** non è un test indipendente cieco: l'analisi precedente aveva già esaminato i risultati sull'intera storia. È un controllo cronologico esplorativo, non una validazione fuori campione definitiva. La validazione indipendente sarà prospettica, con regole congelate.", "",
        "| Politica | ETF | CAGR medio | CAGR mediano | Rendimento totale medio | Drawdown medio | Esposizione media | Operazioni medie |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"
    ]
    for row in oos_summary.itertuples(index=False):
        oos_lines.append(f"| {labels[row.policy]} | {row.etfs} | {row.mean_cagr:.2%} | {row.median_cagr:.2%} | {row.mean_total_return:.2%} | {row.mean_max_drawdown:.2%} | {row.mean_exposure:.2%} | {row.mean_transactions:.1f} |")
    oos_lines += ["", "## Risultati per ETF", "", "| ETF | Periodo test | Policy | CAGR | Rendimento | Drawdown | Esposizione | Operazioni |", "|---|---|---|---:|---:|---:|---:|---:|"]
    for row in oos.sort_values(["ticker", "policy"]).itertuples(index=False):
        oos_lines.append(f"| {row.ticker} | {row.start_date}–{row.end_date} | {labels[row.policy]} | {row.cagr:.2%} | {row.total_return:.2%} | {row.max_drawdown:.2%} | {row.exposure:.2%} | {row.transactions} |")
    oos_lines += ["", "## Protocollo prospettico", "", "Le tre regole restano congelate. Si registrano segnali, prezzi di esecuzione, posizione residua e P&L di ciascuna regola in modalità shadow. Nessuna regola viene promossa sulla base di questo holdout esplorativo.", ""]
    (reports / "KAMA_CLOUD_EXIT_POLICY_PSEUDO_OOS.md").write_text("\n".join(oos_lines), encoding="utf-8")
    events.to_csv(reports / "kama_cloud_exit_policy_events.csv", index=False)

    summary = (detail.groupby("policy", as_index=False)
        .agg(etfs=("ticker", "nunique"), mean_cagr=("cagr", "mean"),
             median_cagr=("cagr", "median"), mean_total_return=("total_return", "mean"),
             mean_max_drawdown=("max_drawdown", "mean"), median_max_drawdown=("max_drawdown", "median"),
             mean_exposure=("exposure", "mean"), mean_transactions=("transactions", "mean"),
             mean_final_position=("final_position_pct", "mean")))
    summary.to_csv(reports / "kama_cloud_exit_policy_summary.csv", index=False)

    lines = [
        "# KAMA CLOUD ELASTIC 2.0 — confronto delle politiche di uscita", "",
        f"ETF eleggibili analizzati: **{detail.ticker.nunique() if not detail.empty else 0}**. "
        "Ingressi invariati rispetto al modello two_25; segnali alla chiusura ed esecuzione all'apertura successiva.",
        "Nessun costo, spread, imposta o dividendo incluso. Medie calcolate dando lo stesso peso a ciascun ETF.", "",
        "| Politica | ETF | CAGR medio | CAGR mediano | Rendimento totale medio | Drawdown medio | Esposizione media | Operazioni medie |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"
    ]
    for row in summary.itertuples(index=False):
        lines.append(
            f"| {labels[row.policy]} | {row.etfs} | {row.mean_cagr:.2%} | {row.median_cagr:.2%} | "
            f"{row.mean_total_return:.2%} | {row.mean_max_drawdown:.2%} | "
            f"{row.mean_exposure:.2%} | {row.mean_transactions:.1f} |"
        )
    lines += [
        "", "## Regole testate", "",
        "- **Uscita totale:** mantiene la vendita del 50% sulla prima contrazione della nuvola verde; liquida tutto al primo passaggio al rosso.",
        "- **50/50:** stessa riduzione in verde; al primo rosso vende 50 punti percentuali di capitale e liquida il residuo dopo 3 chiusure consecutive rosse.",
        "- **25/25/50:** al primo rosso vende 25 punti; dopo 3 chiusure rosse vende altri 25; vende il residuo solo con breadth <= -0,80, peggioramento della breadth su 3 sedute <= -0,10 e nuvola ancora in restringimento.",
        "", "## Limiti", "",
        "Confronto storico in-sample, non prova predittiva. La media equal-weight dei CAGR dei singoli ETF non è il rendimento di un portafoglio investibile. "
        "Le soglie della terza regola sono ipotesi da validare su un periodo cronologico non usato per la taratura. "
        "Il confronto non implica che si possa vendere esattamente sul massimo: usa solo informazioni disponibili alla chiusura e l'esecuzione all'apertura successiva.",
        ""
    ]
    (reports / "KAMA_CLOUD_EXIT_POLICY_COMPARISON.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
