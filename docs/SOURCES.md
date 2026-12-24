# Registro fonti anagrafiche

Aggiornato il 24/12/2026 in base ai file caricati nella conversazione.

## Fonte 1 — big_segnali (11).xlsx
- Foglio: `big`
- Righe: 2.309; ticker univoci: 2.309; ISIN univoci: 2.309.
- Tipo: 2.181 ETF, 77 ETP, 51 ETC.
- Classe: 1.607 azionari, 416 obbligazionari, 204 leva/short, 76 materie prime, 6 cripto.
- Universo candidato iniziale: 2.021 ETF azionari/obbligazionari non a leva.
- Ultima barra dichiarata nel foglio: 22/12/2026.
- Il foglio contiene molte colonne di segnali di altri sistemi. Non saranno riutilizzate come segnali del modello KAMA Cloud Elastic.

## Fonte 2 — geografia_index_user_53.csv
- Righe: 53; ticker univoci: 53.
- 34 ticker già presenti nella fonte 1; 19 ticker aggiuntivi.
- Le righe originali sono conservate in `data/sources/geografia_index_user_53.csv`.
- Lo stato di verifica è mantenuto come fornito; non equivale a verifica indipendente.

## Criterio di consolidamento
Il consolidamento finale avverrà per ISIN e, in assenza di ISIN, per ticker + borsa. Il ticker da solo non identifica in modo univoco uno strumento tra mercati diversi. Prima dell'inclusione nel motore saranno controllati esistenza dello strumento, mercato, valuta, storico prezzi, continuità e sufficienza delle sedute.

## Stato
Catalogazione iniziale in corso. Non è ancora stato creato un universo operativo definitivo né è stato avviato un backtest.
