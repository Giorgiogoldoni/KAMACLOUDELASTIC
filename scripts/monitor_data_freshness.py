from __future__ import annotations

import csv
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COVERAGE = ROOT / "data/sources/predictor/data_coverage.csv"
OUTPUT = ROOT / "reports/DAILY_MONITOR.md"

def main() -> None:
    with COVERAGE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    eligible = [r for r in rows if r["status"] in {"downloaded", "downloaded_with_gaps"}]
    excluded = [r for r in rows if r["status"] not in {"downloaded", "downloaded_with_gaps"}]
    dates = sorted({r["last_date"] for r in rows if r.get("last_date")})
    latest = dates[-1] if dates else "NON DISPONIBILE"
    run_day = datetime.now(timezone.utc).date()
    latest_day = date.fromisoformat(latest) if latest != "NON DISPONIBILE" else None
    if run_day.weekday() >= 5:
        freshness = "Weekend: nessuna nuova seduta ordinaria attesa."
    elif latest_day == run_day:
        freshness = "La copertura contiene osservazioni datate oggi; verificare comunque le singole borse."
    else:
        freshness = ("Nessuna osservazione datata oggi. Non classificare automaticamente come festivo: "
                     "verificare calendario della borsa e ritardo del provider. Nessun prezzo viene inventato.")
    warnings = [r for r in eligible if r["quality_status"] == "warning_gaps"]
    blocked = [r for r in excluded]
    lines = [
        "# Monitor giornaliero KAMA CLOUD ELASTIC 2.0",
        "",
        f"- Controllo UTC: {datetime.now(timezone.utc).isoformat(timespec='minutes')}",
        f"- Ultima data presente nel registro qualità: **{latest}**",
        f"- Serie registrate: **{len(rows)}**; idonee: **{len(eligible)}**; escluse: **{len(excluded)}**",
        f"- Serie idonee con gap ordinari: **{len(warnings)}**",
        f"- Stato freschezza: {freshness}",
        "",
        "## Serie escluse",
        "",
        "| Ticker | Motivo | Flag |",
        "|---|---|---:|",
    ]
    lines.extend(f"| {r['ticker_registry']} | {r['quality_status']} | {r['quality_flags']} |" for r in blocked)
    lines += [
        "",
        "## Limiti del controllo",
        "",
        "Questo monitor legge il registro qualità e i prezzi già versionati nel repository. "
        "Non scarica nuove quotazioni e non certifica che una giornata senza osservazioni sia festiva. "
        "Un aggiornamento dei prezzi richiede un processo separato di download, validazione e riconciliazione.",
        "",
    ]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")

if __name__ == "__main__":
    main()
