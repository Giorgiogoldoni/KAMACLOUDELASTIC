# KAMA CLOUD ELASTIC 2.0 — audit delle uscite

Universo eleggibile del repository, variante ingressi two_25. Prezzi OHLC; segnale alla chiusura ed esecuzione all'apertura successiva.

## Risultato complessivo

- Vendite analizzate: **2632**.
- Uscite in utile rispetto al costo medio: **63.0%**.
- Rendimento medio delle quantità vendute rispetto al costo medio: **1.64%**.
- P&L realizzato cumulato: **2016.47 punti percentuali del capitale iniziale**.

## Rendimento dell'ETF dopo l'esecuzione della vendita

| Orizzonte | Vendite con dato | Rendimento medio sottostante | Vendite seguite da rialzo |
|---|---:|---:|---:|
| 5 sedute | 2625 | 0.14% | 56.8% |
| 10 sedute | 2605 | 0.27% | 58.9% |
| 20 sedute | 2596 | 0.71% | 61.5% |

## Dettaglio per tipo di uscita

| Tipo | Vendite | % uscite in utile | Rendimento medio uscita | P&L realizzato (punti capitale) |
|---|---:|---:|---:|---:|
| red_confirmation_exit | 1368 | 37.3% | -0.10% | -214.26 |
| green_contraction_sell_50 | 1264 | 90.8% | 3.53% | 2230.73 |

## Interpretazione e limiti

Il rendimento successivo alla vendita misura il movimento del sottostante dopo l'esecuzione: non è il rendimento perso dal portafoglio, perché il modello può rientrare nel frattempo. Le finestre 5/10/20 sedute possono sovrapporsi. Il P&L realizzato usa costo medio ponderato, non include costi, fiscalità o dividendi. Questi risultati sono descrittivi in-sample e non certificano la validità futura delle uscite.

Il CSV allegato contiene ogni vendita, prezzo, costo medio, P&L e rendimenti successivi.
