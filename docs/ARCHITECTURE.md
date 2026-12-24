# Piano tecnico iniziale

## Sequenza vincolante

1. Ispezione degli script e dei workflow nel repository master PredictorChatGPT.
2. Inventario delle dipendenze, del formato dati e dei test esistenti.
3. Replica del motore senza modificare le regole.
4. Test di parità su serie campione e confronto dei segnali giorno per giorno.
5. Importazione controllata del catalogo ETF e validazione dei ticker.
6. Backtest, audit delle uscite e holdout congelato.
7. Dashboard e workflow schedulati solo dopo la verifica dei passaggi precedenti.

## Separazione dei livelli

- Data layer: OHLC, valuta, fonte, timestamp e controlli qualità.
- Indicator layer: 19 KAMA, larghezza, colore, pendenza e velocità diagnostiche.
- Signal layer: segnali e tranche della variante normativa.
- Execution layer: apertura successiva, posizioni, liquidità e costo medio teorico.
- Audit layer: B&H, drawdown, turnover, operazioni e confronti.
- Presentation layer: classifica, grafici e ledger; non contiene logica di trading.

## Regola anti-confusione

Un workflow verde certifica soltanto l'esecuzione tecnica del workflow. Non certifica la validità del modello, la qualità dei dati o la redditività della strategia. Ogni pagina deve mostrare separatamente questi stati.
