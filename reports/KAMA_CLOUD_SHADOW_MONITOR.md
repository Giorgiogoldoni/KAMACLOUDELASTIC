# KAMA Cloud Elastic 2.0 — monitor prospettico shadow

- Esecuzione UTC: 2026-12-30T22:51+00:00
- Ultima seduta presente nei dati: **2026-12-30**
- File OHLCV riscritti dopo il controllo provider: **40**
- Serie con una nuova data prezzo rispetto allo storico precedente: **40**
- Serie con snapshot valido sull'ultima seduta disponibile nell'universo: **40**
- Eventi shadow storici registrati: **57**
- Nuovi eventi registrati in questa esecuzione: **12**

## Ultima data disponibile per ETF

| ETF | Ultimo prezzo nel CSV | Ultimo segnale calcolato | Ultima seduta eseguibile nel test | Stato qualità |
|---|---|---|---|---|
| SPEQ.MI | 2026-12-23 | — | — | blocked_price_anomaly |
| MWEQ.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| MEEQ.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| IEWQ.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| WELE.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| IWMO.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| XDEM.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| QDVA.DE | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| IEMO.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| IWVL.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| XDEV.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| IEVL.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| IWQU.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| IEQU.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| IAPD.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| QDVB.DE | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| XDEQ.MI | 2026-12-23 | — | — | blocked_severe_gap |
| QCEU.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| MCEU.PA | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| QDVI.DE | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| VCEU.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| VHYA.MI | 2026-12-23 | — | — | insufficient_history |
| SEME.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| INRG.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| QDVE.DE | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| HMCH.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| SMEA.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| SWDA.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| SJPA.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| CSPXJ.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| CSSPX.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| ISAC.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| CIBR.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| XAIX.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| EIMI.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| XDWH.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| RBOT.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | pass |
| NDIA.MI | 2026-12-23 | — | — | blocked_severe_gap |
| WWRD.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| WSPE.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| WS5X.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| WNAS.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| WRTY.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |
| WSPX.MI | 2026-12-30 | 2026-12-30 | 2026-12-29 | warning_gaps |

## Regole congelate

- **full_red**: Uscita totale al primo rosso
- **half_then_confirm**: 50% al primo rosso + saldo dopo 3 sedute rosse
- **25_25_50**: 25% + 25% + saldo su pendenza/accelerazione

## Problemi di aggiornamento

- Nessun errore di download rilevato.

## Limiti

Modalità shadow: nessun ordine reale. Gli eventi sono ricostruiti dal motore storico congelato e vengono aggiunti al registro una sola volta; le quotazioni possono essere corrette dal provider. Le tre curve restano confronti teorici, non raccomandazioni operative. Dati non aggiornati o assenti non vengono sostituiti con prezzi stimati.
