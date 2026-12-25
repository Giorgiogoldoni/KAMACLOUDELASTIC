# Monitor giornaliero KAMA CLOUD ELASTIC 2.0

- Controllo UTC: 2026-12-25T19:50+00:00
- Ultima data presente nel registro qualità: **2026-12-23**
- Serie registrate: **38**; idonee: **34**; escluse: **4**
- Serie idonee con gap ordinari: **10**
- Stato freschezza: Nessuna osservazione datata oggi. Non classificare automaticamente come festivo: verificare calendario della borsa e ritardo del provider. Nessun prezzo viene inventato.

## Serie escluse

| Ticker | Motivo | Flag |
|---|---|---:|
| SPEQ | blocked_price_anomaly | 2 |
| XDEQ | blocked_severe_gap | 18 |
| VHYA.MI | insufficient_history | 0 |
| NDIA.MI | blocked_severe_gap | 1 |

## Limiti del controllo

Questo monitor legge il registro qualità e i prezzi già versionati nel repository. Non scarica nuove quotazioni e non certifica che una giornata senza osservazioni sia festiva. Un aggiornamento dei prezzi richiede un processo separato di download, validazione e riconciliazione.
