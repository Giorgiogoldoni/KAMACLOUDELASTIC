# Registro fonti anagrafiche

Aggiornato il 24/12/2026 dopo lettura diretta dei due file originali.

## Fonte 1 — big_segnali (11).xlsx
- Foglio: `big`; dimensione: 2.309 righe × 66 colonne.
- Ticker univoci: 2.309; ISIN univoci: 2.309.
- Tipo: 2.181 ETF, 77 ETP, 51 ETC.
- Classe: 1.607 azionari, 416 obbligazionari, 204 leva/short, 76 materie prime, 6 cripto.
- Candidati core dopo esclusione di leva e inversi: 2.020 ETF azionari/obbligazionari.
- Freschezza del campo `Ultima barra`: 1.919 righe al 22/12/2026; 15 al 23/12/2026; 151 al 17/12; 66 al 16/12; 65 al 15/12; 17 al 14/12; 75 precedenti al 14/12. Nessuna data mancante.
- Quindi il dataset non è sincronizzato: la maggioranza ha barra al 22/12, ma non tutti. La data più recente presente è 23/12/2026.
- Il foglio contiene segnali di altri sistemi. Sono esclusi dal motore KAMA Cloud Elastic: vengono conservati soltanto i metadati anagrafici e i campi di classificazione necessari.

## Fonte 2 — geografia_index_user_53.csv
- Righe e ticker univoci: 53.
- 34 ticker già presenti nella fonte 1; 19 ticker aggiuntivi.
- File conservato in `data/sources/geografia_index_user_53.csv`.
- Lo stato di verifica è mantenuto come fornito; non equivale a verifica indipendente.

## Import da PREDICTORCHATGPT e FactorChatGPT
- Importati nel repository i file sorgente `universe_registry.csv`, `factor_universe.csv`, `research_supplement.csv` e `data_coverage.csv`, sotto `data/sources/predictor/`.
- Importati tutti i 38 file CSV di prezzi storici presenti in `PREDICTORCHATGPT/data/prices/`, sotto `data/prices/predictor/`. Verifica effettuata confrontando l'elenco completo dei file sorgente con quello copiato: 38 su 38, nessun file mancante.
- Il registro contiene 38 strumenti; questo è un universo specializzato Factor/Predictor, non sostituisce il catalogo BIG di 2.020 candidati core.
- Il controllo `data_coverage.csv` ammette 34 serie (`downloaded` o `downloaded_with_gaps`) e ne esclude 4: SPEQ (anomalia prezzo), XDEQ e NDIA (gap severi), VHYA (storico insufficiente).
- Al controllo del 24/12/2026, tutte le 38 serie registrate riportano ultima osservazione al 23/12/2026. Dieci delle 34 ammesse hanno gap ordinari segnalati; non vengono corretti automaticamente.
- I prezzi sono una copia delle fonti presenti nel repository master al momento dell'importazione: non vengono aggiornati automaticamente. Ogni aggiornamento deve rigenerare il registro qualità prima del backtest.

## Integrazione WisdomTree (30/12/2026)\n\nAggiunti al registro anagrafico sei strumenti quotati su Borsa Italiana: WWRD (XS3151433813), WSPE (XS3151431957), WS5X (XS2427362145), WNAS (XS3003325795), WRTY (XS3003324129) e WSPX (XS2427355958). Sono ETP collateralizzati emessi da WisdomTree, non ETF UCITS in senso giuridico, anche quando il prodotto è UCITS-eligible. I ticker Yahoo attesi sono rispettivamente WWRD.MI, WSPE.MI, WS5X.MI, WNAS.MI, WRTY.MI e WSPX.MI.\n\nIl workflow shadow scaricherà lo storico iniziale da Yahoo Finance per i simboli nuovi, ma li manterrà nello stato `pending_quality_review`: non entrano nei calcoli, nei segnali o nelle classifiche finché la qualità OHLC e la continuità dello storico non saranno verificate e lo stato non verrà esplicitamente ammesso. Fonti: scheda prodotti WisdomTree e relativo product list ufficiale.\n\n## Criterio di consolidamento
ISIN è la chiave primaria; in assenza di ISIN si usa ticker + borsa. Non deduplicare strumenti diversi solo perché replicano lo stesso indice. Prima dell'inclusione nel motore saranno controllati esistenza dello strumento, mercato, valuta, storico prezzi, continuità e sufficienza delle sedute.

## Stato
Censimento e riconciliazione iniziale completati. Il catalogo normalizzato delle 2.309 righe è stato generato localmente, ma non è ancora pubblicato integralmente in questo repository. I 53 ticker geografici sono presenti come file sorgente; i ticker non verificati restano candidati. Non è stata completata la verifica strumento per strumento né l'importazione degli storici prezzi. Nessun backtest è stato avviato.
