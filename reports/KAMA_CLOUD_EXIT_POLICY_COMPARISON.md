# KAMA CLOUD ELASTIC 2.0 — confronto delle politiche di uscita

ETF eleggibili analizzati: **39**. Ingressi invariati rispetto al modello two_25; segnali alla chiusura ed esecuzione all'apertura successiva.
Nessun costo, spread, imposta o dividendo incluso. Medie calcolate dando lo stesso peso a ciascun ETF.

| Politica | ETF | CAGR medio | CAGR mediano | Rendimento totale medio | Drawdown medio | Esposizione media | Operazioni medie |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 39 | 5.72% | 5.64% | 63.59% | -17.98% | 49.29% | 193.9 |
| Uscita totale al primo rosso | 39 | 6.25% | 6.13% | 76.23% | -18.51% | 51.15% | 176.3 |
| 50% al primo rosso + 50% dopo 3 sedute rosse | 39 | 4.24% | 4.49% | 45.00% | -14.70% | 42.21% | 171.2 |

## Regole testate

- **Uscita totale:** mantiene la vendita del 50% sulla prima contrazione della nuvola verde; liquida tutto al primo passaggio al rosso.
- **50/50:** stessa riduzione in verde; al primo rosso vende 50 punti percentuali di capitale e liquida il residuo dopo 3 chiusure consecutive rosse.
- **25/25/50:** al primo rosso vende 25 punti; dopo 3 chiusure rosse vende altri 25; vende il residuo solo con breadth <= -0,80, peggioramento della breadth su 3 sedute <= -0,10 e nuvola ancora in restringimento.

## Limiti

Confronto storico in-sample, non prova predittiva. La media equal-weight dei CAGR dei singoli ETF non è il rendimento di un portafoglio investibile. Le soglie della terza regola sono ipotesi da validare su un periodo cronologico non usato per la taratura. Il confronto non implica che si possa vendere esattamente sul massimo: usa solo informazioni disponibili alla chiusura e l'esecuzione all'apertura successiva.
