from __future__ import annotations

"""Daily KAMA Cloud Elastic operations summary.

Uses the frozen two_25 entry model and the current E exit rule from the
research engine. Signals are observed at close and executed at next session
open. Percentages are portfolio allocation points, never ETF share counts.
"""

from pathlib import Path
import pandas as pd

from predictorchatgpt.data_quality import eligible_price_paths
from backtest_kama_cloud_red_contraction_tranches import build_signals, simulate

ROOT = Path(__file__).resolve().parents[1]
PRICES = ROOT / "data/prices/predictor"
COVERAGE = ROOT / "data/sources/predictor/data_coverage.csv"
REPORTS = ROOT / "reports"
VARIANT = 2
CSV_PATH = REPORTS / "KAMA_CLOUD_DAILY_OPERATIONS.csv"
MD_PATH = REPORTS / "KAMA_CLOUD_DAILY_OPERATIONS.md"

REASON_LABELS = {
    "red_contraction_tranche_1_of_2": "ACQUISTA",
    "red_contraction_tranche_2_of_2": "ACQUISTA",
    "green_confirmation_add_50": "ACQUISTA",
    "green_contraction_sell_50": "VENDI",
    "red_confirmation_exit": "VENDI",
}


def main() -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    coverage = pd.read_csv(COVERAGE).fillna("")
    eligible = eligible_price_paths(PRICES, COVERAGE)
    rows: list[dict] = []
    skipped: list[str] = []

    for path in eligible:
        ticker = path.stem.replace("_", ".")
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        if not {"Open", "High", "Low", "Close"}.issubset(frame.columns):
            skipped.append(ticker)
            continue
        signals = build_signals(frame)
        if signals.empty or len(signals) < 4:
            skipped.append(ticker)
            continue

        stats, events = simulate(signals, ticker, VARIANT, start_date="2026-01-01")
        if stats is None:
            skipped.append(ticker)
            continue

        # The last bar is the most recent execution session; the preceding
        # two bars are the latest closes whose next-open executions are known.
        signal_window = {
            pd.Timestamp(x).date().isoformat()
            for x in signals.index[-3:-1]
        }
        last_close_date = pd.Timestamp(signals.index[-1]).date().isoformat()
        last_close = float(signals.iloc[-1]["close"])
        event_rows = events.to_dict("records") if not events.empty else []
        last_event = event_rows[-1] if event_rows else None
        current_position = float(last_event["new_position"]) if last_event else 0.0

        recent = [
            e for e in event_rows
            if pd.Timestamp(e["signal_date"]).date().isoformat() in signal_window
        ]
        action_event = recent[-1] if recent else None
        if action_event:
            reason = str(action_event["reason"])
            action = REASON_LABELS.get(reason, "MOVIMENTO")
            signal_date = pd.Timestamp(action_event["signal_date"]).date().isoformat()
            execution_date = pd.Timestamp(action_event["execution_date"]).date().isoformat()
            tranche = abs(float(action_event["new_position"]) -
                          float(action_event["old_position"])) * 100.0
            position_after = float(action_event["new_position"]) * 100.0
            execution_price = float(action_event["execution_open"])
        else:
            action = "MANTIENI" if current_position > 0 else "FUORI POSIZIONE"
            signal_date = ""
            execution_date = ""
            tranche = 0.0
            position_after = current_position * 100.0
            execution_price = float("nan")
            reason = "nessun nuovo evento nelle ultime due sedute decisionali"

        cov = coverage.loc[coverage["yahoo_symbol"].eq(ticker)]
        quality = str(cov.iloc[0]["quality_status"]) if not cov.empty else "non registrata"
        rows.append({
            "ticker": ticker,
            "azione": action,
            "data_segnale": signal_date,
            "data_esecuzione": execution_date,
            "tranche_pct": round(tranche, 2),
            "posizione_cumulata_residua_pct": round(position_after, 2),
            "prezzo_esecuzione": execution_price,
            "ultimo_close": last_close,
            "data_ultimo_close": last_close_date,
            "ultimo_movimento_storico": (
                str(last_event["reason"]) if last_event else "nessuno"
            ),
            "data_ultimo_movimento": (
                pd.Timestamp(last_event["execution_date"]).date().isoformat()
                if last_event else ""
            ),
            "qualita_dati": quality,
            "nota": reason,
        })

    result = pd.DataFrame(rows).sort_values("ticker")
    result.to_csv(CSV_PATH, index=False, float_format="%.4f")

    latest_data_date = max((r["data_ultimo_close"] for r in rows), default="NON DISPONIBILE")
    latest_signal_dates = sorted({
        d for r in rows for d in [r["data_segnale"]] if d
    })
    recent_actions = result[result["azione"].isin(["ACQUISTA", "VENDI"])]
    lines = [
        "# KAMA Cloud Elastic — riepilogo operativo giornaliero",
        "",
        f"- Ultima data prezzo disponibile nell'universo: **{latest_data_date}**",
        f"- ETF elaborati: **{len(result)}**",
        f"- ETF non elaborati: **{len(skipped)}**",
        f"- Movimenti recenti rilevati: **{len(recent_actions)}**",
        "",
        "Le date segnale sono le chiusure delle ultime due sedute decisionali disponibili; "
        "l'esecuzione simulata avviene all'apertura della seduta successiva.",
        "",
        "## Operazioni recenti e posizione",
        "",
        "| ETF | Azione | Data segnale | Data esecuzione | Tranche | Posizione dopo | Prezzo esecuzione | Ultimo close | Data prezzo | Qualità |",
        "|---|---|---|---|---:|---:|---:|---:|---|---|",
    ]
    for r in rows:
        px = "—" if pd.isna(r["prezzo_esecuzione"]) else f'{r["prezzo_esecuzione"]:.4f}'
        lines.append(
            f'| {r["ticker"]} | {r["azione"]} | {r["data_segnale"] or "—"} | '
            f'{r["data_esecuzione"] or "—"} | {r["tranche_pct"]:.0f}% | '
            f'{r["posizione_cumulata_residua_pct"]:.0f}% | {px} | '
            f'{r["ultimo_close"]:.4f} | {r["data_ultimo_close"]} | {r["qualita_dati"]} |'
        )
    lines += [
        "",
        "## Regole di lettura",
        "",
        "- **Tranche** = variazione della posizione in punti percentuali: 25%, 50% o quota effettivamente venduta.",
        "- **Posizione dopo** = esposizione cumulata dopo l'acquisto o residua dopo la vendita.",
        "- **MANTIENI** = nessun nuovo movimento nelle ultime due sedute decisionali; viene mostrata la posizione ricostruita dal motore.",
        "- **FUORI POSIZIONE** = posizione simulata pari a zero.",
        "- Le percentuali sono quote del capitale teorico, non numero di quote ETF.",
        "",
        "## Regole modello incluse",
        "",
        "- Ingressi: 25% + 25% sui restringimenti rossi; 50 punti percentuali aggiuntivi alla conferma verde, con tetto massimo del 100%.",
        "- Uscite: vendita di 50 punti percentuali al primo restringimento verde confermato soltanto se la posizione è almeno al 100%, una sola volta per fase verde; liquidazione del residuo al cambio confermato al rosso.",
        "- Segnale alla chiusura ed esecuzione simulata all'apertura successiva.",
        "",
        "## Limiti",
        "",
        "Questo è un riepilogo di ricerca simulata, non un registro di ordini reali né una raccomandazione. "
        "Le posizioni sono ricostruite dal 01/01/2026, usando lo storico precedente soltanto per il warm-up degli indicatori; "
        "non vanno confuse con il registro shadow delle politiche alternative. "
        "Dati mancanti o non idonei non vengono sostituiti con stime.",
        "",
    ]
    if skipped:
        lines += ["ETF non elaborati: " + ", ".join(sorted(skipped)), ""]
    MD_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"daily operations complete: data={latest_data_date}, "
        f"etfs={len(result)}, recent_actions={len(recent_actions)}, skipped={len(skipped)}"
    )


if __name__ == "__main__":
    main()
