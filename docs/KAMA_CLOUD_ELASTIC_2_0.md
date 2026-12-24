# Protocollo KAMA Cloud Elastic 2.0

Questo file identifica la specifica normativa. La fonte canonica e gli aggiornamenti del modello restano nel repository master:

[PredictorChatGPT — KAMA CLOUD ELASTIC 2.0](https://github.com/Giorgiogoldoni/PREDICTORCHATGPT/blob/main/docs/KAMA_CLOUD_ELASTIC_2_0.md)

## Definizioni congelate

- Nuvola composta da 19 KAMA con periodi 5, 10, ..., 95.
- Larghezza: `log(max(KAMA_5...KAMA_95) / min(KAMA_5...KAMA_95))`.
- Colore determinato dal breadth delle pendenze logaritmiche a 5 sedute: VERDE se almeno il 60% delle componenti valide sale; ROSSO se almeno il 60% scende; sono richieste almeno 15 componenti valide; altrimenti NEUTRO.
- Primo restringimento confermato: prima chiusura con larghezza inferiore alla seduta precedente, dopo un massimo locale confermato senza look-ahead.
- Segnale alla chiusura; esecuzione teorica all'apertura successiva.

## Entrate — variante two_25

1. 25% al primo restringimento confermato in fase ROSSA.
2. Ulteriore 25% al successivo restringimento in fase ROSSA. Se la larghezza si espande, la tranche resta in attesa fino a un successivo restringimento rosso.
3. 50 punti percentuali aggiuntivi al passaggio confermato al VERDE, con tetto massimo di posizione del 100%. Se è stata eseguita una sola tranche rossa (25%), la conferma verde porta la posizione al 75%. Le tranche rosse non eseguite vengono annullate.
4. Nessuna tranche rossa aggiuntiva oltre il 50% complessivo.

## Uscite

Le uscite sono sperimentali e non promosse. Le varianti A–E sono definite nel documento master e devono essere confrontate mantenendo invariato il motore d'ingresso. Nessun segnale operativo di vendita è autorizzato da questa inizializzazione.

## Confronti e validazione

- Confrontare `two_25` con `single_50` e `three_equal`.
- Confrontare le varianti di uscita A–E, Buy & Hold e modello basato sul solo colore.
- Riportare rendimento totale, CAGR, massimo drawdown, esposizione, turnover, operazioni completate, vincenti/perdenti e risultati per ETF.
- Congelare l'holdout cronologico prima di leggere i risultati.
- Segnale a chiusura ed esecuzione simulata all'apertura successiva.
- Separare risultati storici, holdout e osservazione prospettica.
- Nessun tuning ex post e nessuna promozione automatica.

## Controlli dati

Verificare per ogni ETF ISIN, ticker, borsa, valuta, share class, TER, distribuzione/accumulazione e disponibilità di OHLC. Registrare esplicitamente duplicati, lacune, prezzi non validi, salti anomali ed esclusioni. Non sostituire silenziosamente ticker o dati mancanti.

## Stato

Questa copia locale del protocollo è una scheda di riferimento. In caso di divergenza prevale sempre il documento canonico nel repository PredictorChatGPT. Prima di pubblicare ranking o segnali, il motore di questo repository deve superare test di parità con il master.
