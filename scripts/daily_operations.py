from __future__ import annotations

"""Build the chronological KAMA Cloud Elastic ledger and latest position panel."""

from html import escape
from urllib.parse import quote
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
HTML_PATH = REPORTS / "KAMA_CLOUD_DAILY_OPERATIONS.html"

def action_label(old_position: float, new_position: float) -> str:
    """Return the Italian action name from the actual simulated position change."""
    if new_position > old_position:
        return "ACQUISTO" if old_position <= 0 else "INCREMENTO"
    if new_position < old_position:
        return "RIDUCI"
    return "MANTIENI"


def quality_label(value: str) -> str:
    labels = {
        "pass": "REGOLARE",
        "warning_gaps": "LACUNE NEI DATI",
        "fail": "NON IDONEO",
        "non registrata": "QUALITÀ NON REGISTRATA",
    }
    return labels.get(value, value.replace("_", " ").upper())


def quality_class(value: str) -> str:
    return {
        "pass": "pass",
        "warning_gaps": "warning",
        "fail": "fail",
    }.get(value, "unknown")


def ticker_link(ticker: str) -> str:
    safe = escape(ticker)
    href = quote(ticker, safe="")
    return f'<a class="ticker-link" href="../grafico.html?t={href}">{safe}</a>'


def pct(value: float) -> str:
    return f"{value * 100:.0f}%"


def euro(value: float) -> str:
    return f"€ {value:,.4f}".replace(",", "X").replace(".", ",").replace("X", ".")


def build_html(operations: list[dict], holdings: list[dict], rankings: list[dict], latest_date: str,
               etf_count: int, skipped: list[str]) -> str:
    op_rows = []
    for i, op in enumerate(operations, 1):
        action = op["azione"]
        cls = "buy" if action in ("ACQUISTO", "INCREMENTO") else "sell" if action == "RIDUCI" else "neutral"
        op_rows.append(
            f'<tr><td class="muted">{i}</td>'
            f'<td><strong>{escape(op["data_esecuzione"])}</strong><small>Segnale {escape(op["data_segnale"])}</small></td>'
            f'<td>{ticker_link(op["ticker"])}</td>'
            f'<td><span class="pill {cls}">{action}</span></td>'
            f'<td>{op["tranche_pct"]:.0f}%</td>'
            f'<td><strong>{op["posizione_dopo_pct"]:.0f}%</strong>'
            f'<small>{op["posizione_prima_pct"]:.0f}% → {op["posizione_dopo_pct"]:.0f}%</small></td>'
            f'<td class="num">{euro(op["prezzo_esecuzione"])}</td>'
            f'<td><span class="quality {quality_class(op["qualita_dati"])}">{escape(quality_label(op["qualita_dati"]))}</span></td></tr>'
        )

    holding_rows = []
    for h in holdings:
        holding_rows.append(
            f'<tr><td>{ticker_link(h["ticker"])}</td>'
            f'<td class="weight">{h["posizione_pct"]:.0f}%</td>'
            f'<td class="num">{euro(h["ultimo_close"])}</td>'
            f'<td>{escape(h["data_ultimo_close"])}</td>'
            f'<td><span class="quality {quality_class(h["qualita_dati"])}">{escape(quality_label(h["qualita_dati"]))}</span></td></tr>'
        )

    if not op_rows:
        op_rows.append('<tr><td colspan="8" class="empty">Nessuna operazione registrata nel periodo.</td></tr>')
    if not holding_rows:
        holding_rows.append('<tr><td colspan="5" class="empty">Nessuna posizione aperta alla data disponibile.</td></tr>')

    best_rows = "".join(
        f'<tr><td>{i}</td><td>{ticker_link(item["ticker"])}</td>'
        f'<td class="num positive">+{item["rendimento_pct"]:.2f}%</td></tr>'
        for i, item in enumerate(rankings[:3], 1)
    ) or '<tr><td colspan="3" class="empty">Dati non sufficienti</td></tr>'
    worst_items = sorted(rankings, key=lambda x: (x["rendimento_pct"], x["ticker"]))[:3]
    worst_rows = "".join(
        f'<tr><td>{i}</td><td>{ticker_link(item["ticker"])}</td>'
        f'<td class="num {"negative" if item["rendimento_pct"] < 0 else "neutral"}">'
        f'{item["rendimento_pct"]:+.2f}%</td></tr>'
        for i, item in enumerate(worst_items, 1)
    ) or '<tr><td colspan="3" class="empty">Dati non sufficienti</td></tr>'

    active_count = len(holdings)
    active_weight = sum(h["posizione_pct"] for h in holdings)
    return f"""<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KAMA Cloud Elastic · Registro operativo</title>
<style>
:root{{--ink:#182230;--muted:#667085;--line:#e4e7ec;--paper:#f6f8fb;--blue:#2457a7;--green:#067647;--greenbg:#ecfdf3;--red:#b42318;--redbg:#fef3f2}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}}
header{{background:#fff;border-bottom:1px solid var(--line);padding:22px max(18px,calc((100vw - 1500px)/2)) 18px}}
h1{{font-size:24px;letter-spacing:-.5px;margin:0}}.sub{{color:var(--muted);margin-top:5px;font-size:13px}}
.metrics{{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}}.metric{{background:#f8fafc;border:1px solid var(--line);border-radius:10px;padding:9px 13px;min-width:120px}}.metric b{{display:block;font-size:19px}}.metric span{{color:var(--muted);font-size:11px}}
main{{max-width:1500px;margin:18px auto;padding:0 16px;display:grid;grid-template-columns:minmax(0,1.8fr) minmax(340px,1fr);gap:16px;align-items:start}}
.panel{{background:#fff;border:1px solid var(--line);border-radius:13px;overflow:hidden;box-shadow:0 1px 3px #1018280a}}
.panel-head{{padding:15px 16px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;gap:10px}}
h2{{font-size:16px;margin:0}}.hint{{color:var(--muted);font-size:11px;margin-top:3px}}
.table-wrap{{overflow:auto;max-height:75vh}}table{{width:100%;border-collapse:collapse;white-space:nowrap;font-size:12px}}
th{{position:sticky;top:0;background:#f9fafb;color:#475467;font-size:10px;text-transform:uppercase;letter-spacing:.04em;text-align:left;z-index:1}}
th,td{{padding:10px 11px;border-bottom:1px solid #eef0f3}}tbody tr:hover{{background:#fafcff}}td small{{display:block;color:var(--muted);font-size:10px;margin-top:2px}}
.pill{{display:inline-block;border-radius:20px;padding:3px 8px;font-size:10px;font-weight:700;letter-spacing:.02em}}.buy{{color:var(--green);background:var(--greenbg)}}.sell{{color:var(--red);background:var(--redbg)}}.neutral{{color:#475467;background:#f2f4f7}}
.ticker-link{{color:var(--blue);font-weight:750;text-decoration:none}}.ticker-link:hover{{text-decoration:underline}}
.num{{font-variant-numeric:tabular-nums;text-align:right}}.weight{{font-weight:750;color:var(--blue);font-size:14px}}.muted{{color:#98a2b3}}
.quality{{font-size:10px;color:#475467;background:#f2f4f7;border-radius:5px;padding:3px 6px}}.quality.pass{{color:var(--green);background:var(--greenbg)}}.quality.warning{{color:#93370d;background:#fffaeb}}.quality.fail{{color:var(--red);background:var(--redbg)}}
.side{{position:sticky;top:12px}}.summary{{padding:14px 16px;background:#fbfcfe;border-bottom:1px solid var(--line)}}.summary strong{{font-size:22px}}.summary span{{display:block;color:var(--muted);font-size:11px}}
.note{{padding:13px 15px;color:#475467;font-size:11px;line-height:1.5;background:#fffaeb;border-top:1px solid #fedf89}}
.ranking{{max-width:1500px;margin:16px auto 0;padding:0 16px;display:grid;grid-template-columns:1fr 1fr;gap:16px}}.ranking .panel{{min-width:0}}.ranking table{{white-space:nowrap}}.positive{{color:var(--green);font-weight:800}}.negative{{color:var(--red);font-weight:800}}.neutral{{color:#475467;font-weight:800}}.ranking-note{{padding:10px 14px;color:var(--muted);font-size:10px;border-top:1px solid var(--line)}}\n.empty{{text-align:center;color:var(--muted);padding:24px}}footer{{max-width:1500px;margin:0 auto;padding:0 16px 26px;color:var(--muted);font-size:11px}}
.links a{{color:var(--blue);text-decoration:none;font-weight:650;margin-right:15px}}
@media(max-width:900px){{main{{grid-template-columns:1fr}}main>.side{{order:-1}}.ranking{{grid-template-columns:1fr}}.side{{position:static}}.table-wrap{{max-height:none}}header{{padding:18px}}h1{{font-size:21px}}}}
</style></head><body>
<header><h1>KAMA Cloud Elastic</h1><div class="sub">Registro cronologico delle operazioni · modello ufficiale 25% + 25% / conferma verde +50%</div>
<div class="hint" style="margin-top:12px"><strong>Indicazioni:</strong> ACQUISTO = apre una posizione · INCREMENTO = aumenta una posizione già aperta · RIDUCI = vendita parziale o totale · MANTIENI = nessuna variazione. Le indicazioni descrivono esclusivamente la simulazione.</div><div class="metrics"><div class="metric"><b>{escape(latest_date)}</b><span>Ultima data prezzi</span></div>
<div class="metric"><b>{len(operations)}</b><span>Operazioni registrate</span></div>
<div class="metric"><b>{active_count}</b><span>ETF in posizione</span></div>
<div class="metric"><b>{etf_count}</b><span>ETF elaborati</span></div></div></header>
<section class="ranking">
<section class="panel"><div class="panel-head"><div><h2>🏆 I 3 migliori ETF</h2><div class="hint">Rendimento totale simulato · dal 01/01/2026</div></div></div>
<table><thead><tr><th>#</th><th>ETF</th><th class="num">Rendimento</th></tr></thead><tbody>{best_rows}</tbody></table>
<div class="ranking-note">Classifica calcolata sul rendimento cumulato della strategia KAMA Cloud Elastic 2.0. I ticker aprono il grafico.</div></section>
<section class="panel"><div class="panel-head"><div><h2>I 3 peggiori / meno performanti</h2><div class="hint">Dalla perdita maggiore al rendimento più basso · dal 01/01/2026</div></div></div>
<table><thead><tr><th>#</th><th>ETF</th><th class="num">Rendimento</th></tr></thead><tbody>{worst_rows}</tbody></table>
<div class="ranking-note">Se gli ETF sono tutti in guadagno, sono mostrati quelli che hanno guadagnato meno.</div></section>
</section>
<main>
<section class="panel"><div class="panel-head"><div><h2>Registro operazioni</h2><div class="hint">Dalla più recente alla più vecchia · esecuzione alla seduta successiva</div></div></div>
<div class="table-wrap"><table><thead><tr><th>#</th><th>Data esecuzione</th><th>ETF</th><th>Indicazione</th><th>Tranche</th><th>Posizione dopo</th><th>Prezzo</th><th>Dati</th></tr></thead><tbody>{''.join(op_rows)}</tbody></table></div></section>
<aside class="panel side"><div class="panel-head"><div><h2>Composizione più recente</h2><div class="hint">Posizioni ancora aperte · aggiornamento {escape(latest_date)}</div></div></div>
<div class="summary"><strong>{active_count} ETF</strong><span>Posizioni attive · somma delle percentuali per singolo ETF: {active_weight:.0f}%</span></div>
<div class="table-wrap"><table><thead><tr><th>ETF</th><th>Quota</th><th>Ultimo close</th><th>Data</th><th>Dati</th></tr></thead><tbody>{''.join(holding_rows)}</tbody></table></div>
<div class="note">Nota: la percentuale è la posizione raggiunta dal modello sul singolo ETF. Le strategie sono calcolate separatamente: la somma delle percentuali non è un'allocazione di portafoglio normalizzata al 100%.</div></aside>
</main><footer><div class="links"><a href="KAMA_CLOUD_DAILY_OPERATIONS.csv">Scarica registro CSV</a><a href="KAMA_CLOUD_DAILY_OPERATIONS.md">Versione testo</a><a href="../universe.html">Dashboard KAMA</a></div>
<p>Simulazione dal 01/01/2026, storico precedente usato solo per warm-up. Segnale alla chiusura, esecuzione al successivo prezzo di apertura. Non è un registro di ordini reali.</p>
{('ETF non elaborati: ' + escape(', '.join(skipped))) if skipped else ''}
</footer></body></html>"""


def main() -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    coverage = pd.read_csv(COVERAGE).fillna("")
    eligible = eligible_price_paths(PRICES, COVERAGE)
    operations: list[dict] = []
    holdings: list[dict] = []
    skipped: list[str] = []
    latest_dates: list[str] = []
    rankings: list[dict] = []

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
        if not stats:
            skipped.append(ticker)
            continue
        rankings.append({"ticker": ticker, "rendimento_pct": float(stats["total_return"]) * 100.0})

        last_close_date = pd.Timestamp(signals.index[-1]).date().isoformat()
        latest_dates.append(last_close_date)
        last_close = float(signals.iloc[-1]["close"])
        cov = coverage.loc[coverage["yahoo_symbol"].eq(ticker)]
        quality = str(cov.iloc[0]["quality_status"]) if not cov.empty else "non registrata"

        event_rows = events.to_dict("records") if not events.empty else []
        current_position = float(event_rows[-1]["new_position"]) if event_rows else 0.0
        if current_position > 0:
            holdings.append({
                "ticker": ticker,
                "posizione_pct": current_position * 100.0,
                "ultimo_close": last_close,
                "data_ultimo_close": last_close_date,
                "qualita_dati": quality,
            })

        for event in event_rows:
            reason = str(event["reason"])
            operations.append({
                "ticker": ticker,
                "azione": action_label(float(event["old_position"]), float(event["new_position"])),
                "data_segnale": pd.Timestamp(event["signal_date"]).date().isoformat(),
                "data_esecuzione": pd.Timestamp(event["execution_date"]).date().isoformat(),
                "tranche_pct": abs(float(event["new_position"]) - float(event["old_position"])) * 100.0,
                "posizione_prima_pct": float(event["old_position"]) * 100.0,
                "posizione_dopo_pct": float(event["new_position"]) * 100.0,
                "prezzo_esecuzione": float(event["execution_open"]),
                "ultimo_close": last_close,
                "data_ultimo_close": last_close_date,
                "qualita_dati": quality,
                "causale": reason,
            })

    operations.sort(key=lambda x: (x["data_esecuzione"], x["data_segnale"], x["ticker"]), reverse=True)
    holdings.sort(key=lambda x: (-x["posizione_pct"], x["ticker"]))
    rankings.sort(key=lambda x: (-x["rendimento_pct"], x["ticker"]))
    latest_date = max(latest_dates, default="NON DISPONIBILE")

    columns = [
        "ticker", "azione", "data_segnale", "data_esecuzione", "tranche_pct",
        "posizione_prima_pct", "posizione_dopo_pct", "prezzo_esecuzione",
        "ultimo_close", "data_ultimo_close", "qualita_dati", "causale",
    ]
    pd.DataFrame(operations, columns=columns).to_csv(CSV_PATH, index=False, float_format="%.4f")

    html = build_html(operations, holdings, rankings, latest_date, len(latest_dates), sorted(skipped))
    HTML_PATH.write_text(html, encoding="utf-8")

    lines = [
        "# KAMA Cloud Elastic — registro cronologico",
        "",
        f"- Ultima data prezzi: **{latest_date}**",
        f"- Operazioni registrate dal 01/01/2026: **{len(operations)}**",
        f"- ETF con posizione aperta: **{len(holdings)}**",
        "",
        "## I 3 migliori ETF — rendimento totale simulato",
        "",
        "| Posizione | ETF | Rendimento |",
        "|---:|---|---:|",
    ]
    for i, item in enumerate(rankings[:3], 1):
        lines.append(f'| {i} | {item["ticker"]} | {item["rendimento_pct"]:+.2f}% |')
    lines += [
        "",
        "## I 3 peggiori / meno performanti",
        "",
        "| Posizione | ETF | Rendimento |",
        "|---:|---|---:|",
    ]
    for i, item in enumerate(sorted(rankings, key=lambda x: (x["rendimento_pct"], x["ticker"]))[:3], 1):
        lines.append(f'| {i} | {item["ticker"]} | {item["rendimento_pct"]:+.2f}% |')
    lines += [
        "",
        "Classifica basata sul rendimento totale cumulato della simulazione KAMA Cloud Elastic 2.0 dal 01/01/2026, con prezzi e segnali del medesimo motore del registro. Nessun costo incluso.",
        "",
        "## Composizione più recente",
        "",
        "| ETF | Posizione | Ultimo close | Data prezzo | Qualità |",
        "|---|---:|---:|---|---|",
    ]
    for h in holdings:
        lines.append(
            f'| {h["ticker"]} | {h["posizione_pct"]:.0f}% | {h["ultimo_close"]:.4f} | '
            f'{h["data_ultimo_close"]} | {h["qualita_dati"]} |'
        )
    lines += [
        "",
        "## Significato delle indicazioni",
        "",
        "- **ACQUISTO:** apertura di una nuova posizione.",
        "- **INCREMENTO:** aumento di una posizione già aperta.",
        "- **RIDUCI:** vendita parziale o chiusura completa della posizione.",
        "- **MANTIENI:** nessuna variazione della posizione; non genera un movimento nel registro.",
        "",
        "Le indicazioni descrivono esclusivamente la simulazione sperimentale: non sono ordini reali né raccomandazioni.",
        "",
        "## Registro operazioni — dalla più recente alla più vecchia",
        "",
        "| Data esecuzione | Data segnale | ETF | Indicazione | Tranche | Posizione prima → dopo | Prezzo |",
        "|---|---|---|---|---:|---:|---:|",
    ]
    for op in operations:
        lines.append(
            f'| {op["data_esecuzione"]} | {op["data_segnale"]} | {op["ticker"]} | '
            f'{op["azione"]} | {op["tranche_pct"]:.0f}% | '
            f'{op["posizione_prima_pct"]:.0f}% → {op["posizione_dopo_pct"]:.0f}% | '
            f'{op["prezzo_esecuzione"]:.4f} |'
        )
    lines += [
        "",
        "> Le percentuali sono quote del modello sul singolo ETF. Gli ETF sono simulati separatamente: la somma non rappresenta un portafoglio normalizzato al 100%.",
        "",
        "Segnale alla chiusura ed esecuzione all'apertura successiva. Simulazione dal 01/01/2026; storico precedente usato per il warm-up. Non è un registro di ordini reali.",
    ]
    if skipped:
        lines += ["", "ETF non elaborati: " + ", ".join(sorted(skipped))]
    MD_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(
        f"daily operations complete: latest={latest_date}, "
        f"operations={len(operations)}, active={len(holdings)}, "
        f"etfs={len(latest_dates)}, skipped={len(skipped)}"
    )


if __name__ == "__main__":
    main()
