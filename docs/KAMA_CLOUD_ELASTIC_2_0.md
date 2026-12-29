# Protocollo KAMA Cloud Elastic 2.0

Questo documento contiene la specifica operativa del modello KAMA Cloud Elastic 2.0 mantenuta in questo repository.

## Indicazioni operative mostrate nel registro

- **ACQUISTO:** apertura di una nuova posizione quando la quota precedente è zero.
- **INCREMENTO:** aumento di una posizione già aperta.
- **RIDUCI:** vendita parziale oppure chiusura completa della posizione.
- **MANTIENI:** nessuna variazione della posizione; è uno stato descrittivo e non genera una riga di movimento.

Queste indicazioni descrivono soltanto la simulazione sperimentale: non sono ordini reali né raccomandazioni.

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
5. **Blocco anti-riacquisto:** dopo un'uscita completa per conferma ROSSA, sono bloccate tutte le nuove tranche durante la stessa fase ROSSA, anche se la nuvola si restringe nuovamente. Il blocco si disattiva soltanto al successivo passaggio confermato al VERDE; da quel momento valgono le normali regole di ingresso. Non è previsto un periodo fisso in giorni.

## Uscite — politica sperimentale 25/25/50 per la dashboard

Politica di ricerca confermata per il ledger simulato, senza promozione a segnale operativo:

1. **Primo indebolimento:** al primo restringimento confermato della nuvola in stato VERDE dopo un massimo locale, vendere il 25% delle quantità presenti all'avvio della fase di uscita.
2. **Seconda conferma:** al successivo restringimento verde confermato dopo una nuova espansione e un nuovo massimo locale, vendere un ulteriore 25% delle quantità iniziali della fase.
3. **Cambio di regime:** al passaggio confermato allo stato ROSSO, vendere tutta la quantità residua (saldo; normalmente il 50% iniziale).

Il segnale è rilevato alla chiusura e l'esecuzione simulata avviene all'apertura successiva. Le quantità vendute sono calcolate sulle unità effettivamente detenute, non su percentuali del prezzo. Il costo medio è ponderato; il P&L realizzato è quantità venduta × (prezzo di esecuzione − costo medio precedente). Il P&L non realizzato è calcolato sulla quantità residua al prezzo di chiusura più recente.

## Contabilità simulata

- Capitale convenzionale iniziale: €10.000 per ticker.
- Entrate: 25% + 25% durante restringimenti rossi; ulteriore 50% al cambio confermato al VERDE, con tetto 100%.
- Uscite sperimentali: 25% + 25% + saldo al cambio di regime ROSSO, come sopra.
- Il ledger registra date segnale/esecuzione, direzione e motivo, tranche, prezzo reale OHLC, quantità, posizione residua, costo medio, P&L dell'operazione e P&L realizzato cumulato.
- Heikin Ashi è soltanto una rappresentazione grafica: indicatori, prezzi di esecuzione e contabilità utilizzano OHLC reali.
- Il risultato simulato è lordo di commissioni, spread, imposte e dividendi. Non è un backtest certificato né un ordine operativo.
- La dashboard mostra RRG contro SWDA.MI, usando le sole date comuni disponibili, e Renko con ampiezza fissa pari all'ATR(14) osservato alla prima seduta visibile del 2026.

Questa politica resta sperimentale e deve essere confrontata con Buy & Hold e con le altre varianti prima di qualsiasi promozione.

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

Questo documento è la specifica mantenuta direttamente nel repository KAMACLOUDELASTIC. Il motore, i test e i report pubblicati sono gestiti qui; non esiste un repository esterno da considerare come fonte canonica.
