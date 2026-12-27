# KAMA CLOUD ELASTIC 2.0

Repository autonomo per la replica, l'audit e il monitoraggio del modello KAMA Cloud Elastic 2.0.

**Stato iniziale: ricerca e validazione. Nessun segnale operativo è promosso.**

## Principi

- Il protocollo normativo è mantenuto in [PredictorChatGPT](https://github.com/Giorgiogoldoni/PREDICTORCHATGPT/blob/main/docs/KAMA_CLOUD_ELASTIC_2_0.md).
- Questo repository ospita una replica verificabile: non introduce varianti autonome e non modifica il master.
- Dati, calcolo degli indicatori, segnali, ledger, audit e interfaccia sono separati.
- Nessun risultato viene pubblicato senza indicare fonte, valuta, data dell'ultima seduta e controlli qualità.
- I segnali sono teorici; segnale a chiusura ed esecuzione simulata all'apertura successiva.
- Le uscite restano sperimentali e non sono promosse.

## Catalogo strumenti

- [Registro delle fonti e conteggi](docs/SOURCES.md)
- [Lista geografica candidata (53 ticker)](data/sources/geografia_index_user_53.csv)
- [Registro ETF Predictor/Factor importato (38 strumenti)](data/sources/predictor/universe_registry.csv)
- [Prezzi storici importati (38 file; 34 ammesse dal controllo qualità)](data/prices/predictor/)
- [Registro qualità e limiti](docs/SOURCES.md)
- [Rapporto audit ingressi KAMA Cloud Elastic 2.0](reports/KAMA_CLOUD_RED_CONTRACTION_TRANCHES.md)
- [Risultati per ETF e variante](reports/kama_cloud_red_contraction_tranches_by_etf.csv)
- [Riepilogo delle tre varianti](reports/kama_cloud_red_contraction_tranches_summary.csv)

Il censimento dei file sorgente è stato verificato e i conteggi sono registrati in [import_counts.csv](data/universe/import_counts.csv). Il registro Factor/Predictor e i relativi 38 file prezzi sono stati copiati; 34 superano il controllo qualità attuale e 4 restano escluse; la normalizzazione completa delle 2.309 righe BIG nel catalogo versionato è ancora da pubblicare. I ticker geografici non verificati restano candidati, non strumenti abilitati al backtest.

## Struttura effettiva

- `src/predictorchatgpt/`: replica del calcolo KAMA e controlli qualità dati importati dal master.
- `scripts/backtest_kama_cloud_red_contraction_tranches.py`: confronto riproducibile `single_50`, `two_25` e `three_equal`.
- `tests/`: test unitari della logica di ingresso e delle tranche.
- `data/prices/predictor/`: 38 serie OHLC importate; non sono automaticamente aggiornate.
- `reports/`: output CSV e Markdown prodotti dal workflow di audit.
- `grafico.html`: pagina singola per ticker; grafico e ledger partono dal 01/01/2026, mentre lo storico precedente serve solo al warm-up KAMA.
- `.github/workflows/audit.yml`: test e audit manuale/ad ogni modifica rilevante.
- `.github/workflows/pages.yml`: pubblicazione della dashboard quando GitHub Pages è abilitato.

## Regole di lavoro

1. Prima si replica il master e si testano i risultati su casi campione.
2. Non si aggiungono ottimizzazioni finché la replica non supera i test di parità.
3. Ogni modifica al modello richiede versione, motivazione e confronto con la versione precedente.
4. Nessuna selezione ex post dei soli ETF vincenti.
5. Le finestre di validazione e holdout vengono congelate prima di leggere i risultati.

## Avvio

Il motore KAMA e lo script di confronto ingressi sono stati replicati dal master. Il workflow `KAMA Cloud Elastic audit` esegue i test e genera report come artifact. La parità numerica giorno per giorno con il master e la verifica visiva della dashboard restano controlli da completare.


## Monitor prospettico shadow

Il workflow `KAMA Cloud Elastic prospective shadow` aggiorna le serie OHLCV ammesse da Yahoo Finance nei giorni feriali e registra gli eventi e gli snapshot delle tre politiche di uscita congelate. Non invia ordini e non promuove una regola.

- [Monitor shadow](reports/KAMA_CLOUD_SHADOW_MONITOR.md)
- [Riepilogo operativo giornaliero con tranche e posizione cumulata/residua](reports/KAMA_CLOUD_DAILY_OPERATIONS.md)
- [Registro CSV delle operazioni giornaliere](reports/KAMA_CLOUD_DAILY_OPERATIONS.csv)
- [Registro giornaliero per ETF e politica](reports/KAMA_CLOUD_SHADOW_DAILY.csv)
- [Registro eventi di esecuzione simulata](reports/KAMA_CLOUD_SHADOW_EVENTS.csv)

Il primo run operativo deve riuscire prima che il registro possa essere considerato inizializzato. Se il provider non restituisce nuove barre, il report lo segnala: non vengono inventati prezzi o sedute.


## Dashboard grafico

- [Universo ETF e collegamenti ai grafici](index.html)
- [Grafico KAMA Cloud Elastic 2.0](grafico.html?t=IWMO.MI) — sostituire il ticker nel parametro `t` per aprire un altro strumento.

La pagina grafica usa i file OHLC importati in `data/prices/predictor/`; mostra dal 01/01/2026, usando il periodo precedente soltanto per inizializzare le KAMA. I segnali sono di ricerca; le uscite sono disattivate all'apertura e non costituiscono ordini operativi. Il workflow di pubblicazione Pages è presente in `.github/workflows/pages.yml`.
