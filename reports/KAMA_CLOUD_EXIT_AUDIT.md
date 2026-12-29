# KAMA CLOUD ELASTIC 2.0 — audit delle uscite

Universo eleggibile del repository, variante ingressi two_25. Prezzi OHLC; segnale alla chiusura ed esecuzione all'apertura successiva.

## Risultato complessivo

- Vendite analizzate: **1745**.
- Uscite in utile rispetto al costo medio: **54.3%**.
- Rendimento medio delle quantità vendute rispetto al costo medio: **1.29%**.
- P&L realizzato cumulato: **1056.67 punti percentuali del capitale iniziale**.

## Rendimento dell'ETF dopo l'esecuzione della vendita

| Orizzonte | Vendite con dato | Rendimento medio sottostante | Vendite seguite da rialzo |
|---|---:|---:|---:|
| 5 sedute | 1741 | 0.20% | 57.6% |
| 10 sedute | 1733 | 0.19% | 59.7% |
| 20 sedute | 1729 | 0.62% | 62.5% |

## Dettaglio per tipo di uscita

| Tipo | Vendite | % uscite in utile | Rendimento medio uscita | P&L realizzato (punti capitale) |
|---|---:|---:|---:|---:|
| red_confirmation_exit | 1042 | 32.1% | -0.33% | -243.71 |
| green_contraction_sell_50 | 703 | 87.2% | 3.70% | 1300.37 |

## Interpretazione e limiti

Il rendimento successivo alla vendita misura il movimento del sottostante dopo l'esecuzione: non è il rendimento perso dal portafoglio, perché il modello può rientrare nel frattempo. Le finestre 5/10/20 sedute possono sovrapporsi. Il P&L realizzato usa costo medio ponderato, non include costi, fiscalità o dividendi. Questi risultati sono descrittivi in-sample e non certificano la validità futura delle uscite.

Il CSV allegato contiene ogni vendita, prezzo, costo medio, P&L e rendimenti successivi.
