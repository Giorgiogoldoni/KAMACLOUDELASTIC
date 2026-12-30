from __future__ import annotations

"""Prospective, non-executing shadow monitor for the three frozen exit policies.

Refreshes eligible Yahoo Finance OHLCV series, recalculates the three policy
paths using the existing engine, and appends only newly observed execution
events plus one daily state snapshot. No orders are sent.
"""
from pathlib import Path
import pandas as pd
import yfinance as yf

from predictorchatgpt.data_quality import eligible_price_paths
from predictorchatgpt.shadow_io import read_csv_or_empty
from backtest_kama_cloud_red_contraction_tranches import build_signals
from compare_exit_policies import add_exit_features, simulate_exit_policy

ROOT = Path(__file__).resolve().parents[1]
PRICES = ROOT / "data/prices/predictor"
COVERAGE = ROOT / "data/sources/predictor/data_coverage.csv"
REPORTS = ROOT / "reports"
POLICIES = ("full_red", "half_then_confirm", "25_25_50")
EVENT_COLUMNS = ["ticker", "policy", "signal_date", "execution_date", "reason",
                 "old_position", "new_position", "execution_open", "policy_label", "observed_at_utc"]
DAILY_COLUMNS = ["observed_at_utc", "signal_date", "ticker", "policy", "policy_label",
                 "close", "cloud_colour", "breadth", "breadth_accel", "cloud_width_falling",
                 "position_pct", "latest_policy_event", "last_execution_date",
                 "shadow_start_date", "data_through"]
LABELS = {
    "full_red": "Uscita totale al primo rosso",
    "half_then_confirm": "50% al primo rosso + saldo dopo 3 sedute rosse",
    "25_25_50": "25% + 25% + saldo su pendenza/accelerazione",
}



def bootstrap_new_symbols() -> list[str]:
    """Download full Yahoo history for registry additions, but keep them excluded
    until a separate data-quality review explicitly admits the series."""
    registry_path = ROOT / "data/sources/predictor/universe_registry.csv"
    coverage = pd.read_csv(COVERAGE).fillna("")
    registry = pd.read_csv(registry_path).fillna("")
    known = set(coverage["yahoo_symbol"].astype(str)) | set(coverage["ticker_registry"].astype(str))
    known_bases = {x.replace(".MI", "").replace(".DE", "").replace(".PA", "").replace(".LN", "") for x in known}
    added = []
    for row in registry.itertuples(index=False):
        symbol = str(row.ticker)
        yahoo_symbol = symbol if symbol.endswith((".MI", ".DE", ".PA", ".LN")) else f"{symbol}.MI"
        if symbol in known or yahoo_symbol in known or symbol in known_bases:
            continue
        path = PRICES / f"{yahoo_symbol.replace('.', '_')}.csv"
        try:
            history = yf.download(yahoo_symbol, period="max", interval="1d", auto_adjust=False,
                                  actions=False, progress=False, threads=False,
                                  multi_level_index=False)
            if history is None or history.empty:
                print(f"{yahoo_symbol}: storico non disponibile; resta candidato.")
                continue
            if isinstance(history.columns, pd.MultiIndex):
                history.columns = history.columns.get_level_values(0)
            history = history.reset_index()
            if "Date" not in history.columns:
                history = history.rename(columns={history.columns[0]: "Date"})
            wanted = ["Date", "Open", "High", "Low", "Close", "Volume"]
            if not set(wanted).issubset(history.columns):
                print(f"{yahoo_symbol}: schema OHLCV incompleto; non importato.")
                continue
            history = history[wanted].copy()
            history["Date"] = pd.to_datetime(history["Date"]).dt.tz_localize(None)
            history = history.dropna(subset=["Date", "Open", "High", "Low", "Close"])
            history = history.sort_values("Date").drop_duplicates("Date", keep="last")
            if history.empty:
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            history.to_csv(path, index=False)
            coverage.loc[len(coverage)] = {
                "ticker_registry": symbol, "yahoo_symbol": yahoo_symbol,
                "isin": str(row.isin), "category": str(row.category),
                "status": "pending_quality_review",
                "quality_status": "pending_quality_review",
                "quality_flags": "new_series_requires_manual_review",
                "bars": len(history), "first_date": history["Date"].min().date().isoformat(),
                "last_date": history["Date"].max().date().isoformat(),
            }
            added.append(yahoo_symbol)
            known.add(symbol)
            known.add(yahoo_symbol)
            known_bases.add(symbol)
        except Exception as exc:
            print(f"{yahoo_symbol}: bootstrap non riuscito: {type(exc).__name__}: {exc}")
    coverage.to_csv(COVERAGE, index=False)
    return added

def refresh_prices() -> tuple[list[Path], list[str], list[str]]:
    bootstrapped = bootstrap_new_symbols()
    coverage = pd.read_csv(COVERAGE)
    refreshed, advanced, errors = [], [], []
    errors.extend(f"{symbol}: storico iniziale importato ma escluso fino alla verifica qualità" for symbol in bootstrapped)
    eligible = coverage[coverage["status"].isin(["downloaded", "downloaded_with_gaps"])]
    for row in eligible.itertuples(index=False):
        ticker = str(row.yahoo_symbol)
        path = PRICES / f"{ticker.replace('.', '_')}.csv"
        if not path.exists():
            errors.append(f"{ticker}: file storico assente")
            continue
        try:
            old = pd.read_csv(path, parse_dates=["Date"])
            old_last = pd.to_datetime(old["Date"]).max().date()
            new = yf.download(ticker, period="10d", interval="1d", auto_adjust=False,
                              actions=False, progress=False, threads=False,
                              multi_level_index=False)
            if new is None or new.empty:
                errors.append(f"{ticker}: provider senza nuove barre")
                continue
            if isinstance(new.columns, pd.MultiIndex):
                new.columns = new.columns.get_level_values(0)
            new = new.reset_index()
            if "Date" not in new.columns:
                new = new.rename(columns={new.columns[0]: "Date"})
            wanted = ["Date", "Open", "High", "Low", "Close", "Volume"]
            if not set(wanted).issubset(new.columns):
                errors.append(f"{ticker}: schema OHLCV inatteso")
                continue
            new = new[wanted]
            old["Date"] = pd.to_datetime(old["Date"]).dt.tz_localize(None)
            new["Date"] = pd.to_datetime(new["Date"]).dt.tz_localize(None)
            merged = pd.concat([old, new], ignore_index=True)
            merged = merged.drop_duplicates("Date", keep="last").sort_values("Date")
            merged_last = pd.to_datetime(merged["Date"]).max().date()
            merged.to_csv(path, index=False)
            refreshed.append(path)
            if merged_last > old_last:
                advanced.append(ticker)
            mask = coverage["yahoo_symbol"].eq(ticker)
            coverage.loc[mask, "bars"] = len(merged)
            coverage.loc[mask, "first_date"] = merged["Date"].min().date().isoformat()
            coverage.loc[mask, "last_date"] = merged["Date"].max().date().isoformat()
        except Exception as exc:
            errors.append(f"{ticker}: {type(exc).__name__}: {exc}")
    coverage.to_csv(COVERAGE, index=False)
    return refreshed, advanced, errors


def main() -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    refreshed, advanced, errors = refresh_prices()
    paths = eligible_price_paths(PRICES, COVERAGE)
    event_path = REPORTS / "KAMA_CLOUD_SHADOW_EVENTS.csv"
    daily_path = REPORTS / "KAMA_CLOUD_SHADOW_DAILY.csv"
    old_events = read_csv_or_empty(event_path, EVENT_COLUMNS)
    old_daily = read_csv_or_empty(daily_path, DAILY_COLUMNS)
    seen = set()
    if not old_events.empty:
        seen = set(old_events.apply(lambda r: (r["ticker"], r["policy"], r["execution_date"], r["reason"]), axis=1))
    new_events, snapshots = [], []
    run_now = pd.Timestamp.now(tz="UTC")
    run_day = run_now.date().isoformat()
    run_time = run_now.isoformat(timespec="minutes")

    for path in paths:
        ticker = path.stem.replace("_", ".")
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        if not {"Open", "High", "Low", "Close"}.issubset(frame.columns):
            continue
        base = build_signals(frame)
        if base.empty:
            continue
        signals = add_exit_features(frame, base)
        latest_date = pd.Timestamp(signals.index[-1]).date().isoformat()
        latest = signals.iloc[-1]
        close = float(latest["close"])
        for policy in POLICIES:
            stats, events = simulate_exit_policy(signals, ticker, policy)
            if stats is None:
                continue
            if not events.empty:
                for event in events.to_dict("records"):
                    # Only events whose simulated execution date is on/after launch day
                    # enter the prospective ledger; older trades remain historical context.
                    if str(event["execution_date"]) < run_day:
                        continue
                    key = (event["ticker"], event["policy"], event["execution_date"], event["reason"])
                    if key not in seen:
                        event["policy_label"] = LABELS[policy]
                        event["observed_at_utc"] = run_time
                        new_events.append(event)
                        seen.add(key)
            snapshots.append({
                "observed_at_utc": run_time, "signal_date": latest_date,
                "ticker": ticker, "policy": policy, "policy_label": LABELS[policy],
                "close": close, "cloud_colour": int(latest["colour"]),
                "breadth": float(latest["breadth"]),
                "breadth_accel": float(latest["breadth_accel"]) if pd.notna(latest["breadth_accel"]) else None,
                "cloud_width_falling": bool(latest["width_falling"]),
                "position_pct": stats["final_position_pct"],
                "latest_policy_event": next((e["reason"] for e in reversed(new_events) if e["ticker"] == ticker and e["policy"] == policy), "nessun nuovo evento prospettico"),
                "last_execution_date": next((e["execution_date"] for e in reversed(new_events) if e["ticker"] == ticker and e["policy"] == policy), ""),
                "shadow_start_date": run_day,
                "data_through": stats["end_date"],
            })

    if new_events:
        old_events = pd.concat([old_events, pd.DataFrame(new_events)], ignore_index=True)
    if snapshots:
        old_daily = pd.concat([old_daily, pd.DataFrame(snapshots)], ignore_index=True)
        old_daily = old_daily.drop_duplicates(["signal_date", "ticker", "policy"], keep="last")
    old_events.to_csv(event_path, index=False)
    old_daily.to_csv(daily_path, index=False)

    latest_day = max((x["signal_date"] for x in snapshots), default="NON DISPONIBILE")
    latest_close_count = len({x["ticker"] for x in snapshots if x["signal_date"] == latest_day})
    lines = [
        "# KAMA Cloud Elastic 2.0 — monitor prospettico shadow", "",
        f"- Esecuzione UTC: {run_time}",
        f"- Ultima seduta presente nei dati: **{latest_day}**",
        f"- File OHLCV riscritti dopo il controllo provider: **{len(refreshed)}**",
        f"- Serie con una nuova data prezzo rispetto allo storico precedente: **{len(advanced)}**",
        f"- Serie con snapshot valido sull'ultima seduta disponibile nell'universo: **{latest_close_count}**",
        f"- Eventi shadow storici registrati: **{len(old_events)}**",
        f"- Nuovi eventi registrati in questa esecuzione: **{len(new_events)}**",
        "", "## Ultima data disponibile per ETF", "",
        "| ETF | Ultimo prezzo nel CSV | Ultimo segnale calcolato | Ultima seduta eseguibile nel test | Stato qualità |",
        "|---|---|---|---|---|",
        "", "## Regole congelate", "",
    ]
    coverage_now = pd.read_csv(COVERAGE).fillna("")
    snapshot_by_ticker = {}
    for snap in snapshots:
        snapshot_by_ticker[snap["ticker"]] = snap
    table_lines = []
    for cov in coverage_now.itertuples(index=False):
        ticker = str(cov.yahoo_symbol)
        snap = snapshot_by_ticker.get(ticker)
        if snap:
            signal_date = snap["signal_date"]
            execution_date = snap["data_through"]
        else:
            signal_date = "—"
            execution_date = "—"
        table_lines.append(
            f"| {ticker} | {cov.last_date or '—'} | {signal_date} | {execution_date} | "
            f"{cov.quality_status or cov.status} |"
        )
    header_end = lines.index("|---|---|---|---|---|") + 1
    lines[header_end:header_end] = table_lines
    lines.extend(f"- **{p}**: {LABELS[p]}" for p in POLICIES)
    lines += [
        "", "## Problemi di aggiornamento", "",
        *([f"- {e}" for e in errors] if errors else ["- Nessun errore di download rilevato."]),
        "", "## Limiti", "",
        "Modalità shadow: nessun ordine reale. Gli eventi sono ricostruiti dal motore storico congelato e vengono aggiunti al registro una sola volta; le quotazioni possono essere corrette dal provider. Le tre curve restano confronti teorici, non raccomandazioni operative. Dati non aggiornati o assenti non vengono sostituiti con prezzi stimati.", ""
    ]
    (REPORTS / "KAMA_CLOUD_SHADOW_MONITOR.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"shadow complete: latest={latest_day}, refreshed={len(refreshed)}, snapshots={len(snapshots)}, new_events={len(new_events)}, errors={len(errors)}")
    if not snapshots:
        raise SystemExit("Nessuno snapshot shadow prodotto: controllare dati e universo.")


if __name__ == "__main__":
    main()
