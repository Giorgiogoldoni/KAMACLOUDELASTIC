# Registro fonti anagrafiche

Aggiornato il 24/12/2026 dopo lettura diretta dei due file originali.

## Fonte 1 — big_segnali (11).xlsx
- Foglio: `big`; dimensione: 2.309 righe × 66 colonne.
- Ticker univoci: 2.309; ISIN univoci: 2.309.
- Tipo: 2.181 ETF, 77 ETP, 51 ETC.
- Classe: 1.607 azionari, 416 obbligazionari, 204 leva/short, 76 materie prime, 6 cripto.
- Candidati core dopo esclusione di leva e inversi: 2.020 ETF azionari/obbligazionari.
- Ultima barra dichiarata: 22/12/2026 per 1.919 righe; gli altri strumenti hanno date precedenti.
- Il foglio contiene segnali di altri sistemi. Sono esclusi dal motore KAMA Cloud Elastic.

## Fonte 2 — geografia_index_user_53.csv
- Righe e ticker univoci: 53.
- 34 ticker già presenti nella fonte 1; 19 ticker aggiuntivi.
- File conservato in `data/sources/geografia_index_user_53.csv`.
- Lo stato di verifica è mantenuto come fornito; non equivale a verifica indipendente.

## Criterio di consolidamento
ISIN è la chiave primaria; in assenza di ISIN si usa ticker + borsa. Non deduplicare strumenti diversi solo perché replicano lo stesso indice. Prima dell'inclusione nel motore saranno controllati esistenza dello strumento, mercato, valuta, storico prezzi, continuità e sufficienza delle sedute.

## Stato
Censimento e riconciliazione iniziale completati. Il catalogo è ancora candidato: non è stata completata la verifica dei ticker né l'importazione dei prezzi storici. Nessun backtest è stato avviato.
