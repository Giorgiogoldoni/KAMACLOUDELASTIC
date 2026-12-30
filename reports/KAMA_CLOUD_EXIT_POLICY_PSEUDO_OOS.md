# KAMA Cloud Elastic 2.0 — holdout cronologico esplorativo

Split per ETF: primo 70% delle barre per warm-up, ultimo 30% come test. Il portafoglio test parte da liquidità al cutoff; i dati precedenti servono solo al warm-up degli indicatori. Sono inclusi ETF con almeno 260 barre in entrambi i segmenti.

**Avvertenza:** non è un test indipendente cieco: l'analisi precedente aveva già esaminato i risultati sull'intera storia. È un controllo cronologico esplorativo, non una validazione fuori campione definitiva. La validazione indipendente sarà prospettica, con regole congelate.

| Politica | ETF | CAGR medio | CAGR mediano | Rendimento totale medio | Drawdown medio | Esposizione media | Operazioni medie |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 29 | 7.53% | 6.56% | 25.16% | -12.38% | 48.52% | 73.3 |
| Uscita totale al primo rosso | 29 | 8.05% | 7.29% | 26.67% | -13.73% | 50.01% | 67.5 |
| 50% al primo rosso + 50% dopo 3 sedute rosse | 29 | 6.07% | 4.22% | 18.62% | -11.54% | 41.95% | 65.5 |

## Risultati per ETF

| ETF | Periodo test | Policy | CAGR | Rendimento | Drawdown | Esposizione | Operazioni |
|---|---|---|---:|---:|---:|---:|---:|
| CIBR.MI | 2024-12-27–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 18.21% | 39.77% | -12.97% | 43.14% | 44 |
| CIBR.MI | 2024-12-27–2026-12-28 | Uscita totale al primo rosso | 15.80% | 34.11% | -14.65% | 47.96% | 43 |
| CIBR.MI | 2024-12-27–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 14.57% | 31.29% | -11.63% | 37.52% | 40 |
| CSPXJ.MI | 2022-01-21–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.33% | 6.72% | -14.45% | 48.48% | 113 |
| CSPXJ.MI | 2022-01-21–2026-12-28 | Uscita totale al primo rosso | 1.37% | 6.95% | -13.21% | 49.58% | 101 |
| CSPXJ.MI | 2022-01-21–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.24% | -5.99% | -15.94% | 39.18% | 99 |
| CSSPX.MI | 2022-02-07–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.01% | 33.01% | -7.51% | 48.95% | 113 |
| CSSPX.MI | 2022-02-07–2026-12-28 | Uscita totale al primo rosso | 7.26% | 40.88% | -9.04% | 51.49% | 105 |
| CSSPX.MI | 2022-02-07–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.09% | 21.62% | -10.54% | 43.26% | 99 |
| EIMI.MI | 2023-04-18–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.64% | 31.28% | -16.53% | 53.37% | 89 |
| EIMI.MI | 2023-04-18–2026-12-28 | Uscita totale al primo rosso | 9.15% | 38.20% | -13.34% | 51.37% | 79 |
| EIMI.MI | 2023-04-18–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.99% | 28.35% | -10.71% | 47.83% | 77 |
| HMCH.MI | 2024-08-07–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.96% | 17.44% | -16.24% | 46.71% | 50 |
| HMCH.MI | 2024-08-07–2026-12-28 | Uscita totale al primo rosso | 1.33% | 3.20% | -26.31% | 49.38% | 41 |
| HMCH.MI | 2024-08-07–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.93% | 9.66% | -21.57% | 31.07% | 45 |
| IAPD.MI | 2021-04-22–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.29% | 26.94% | -11.42% | 51.56% | 154 |
| IAPD.MI | 2021-04-22–2026-12-28 | Uscita totale al primo rosso | 3.73% | 23.15% | -12.06% | 50.16% | 141 |
| IAPD.MI | 2021-04-22–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.49% | 15.03% | -13.99% | 41.34% | 143 |
| IEMO.MI | 2023-08-16–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.65% | 20.33% | -15.51% | 52.94% | 66 |
| IEMO.MI | 2023-08-16–2026-12-28 | Uscita totale al primo rosso | 4.04% | 14.26% | -17.19% | 51.85% | 62 |
| IEMO.MI | 2023-08-16–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 0.39% | 1.33% | -15.98% | 45.88% | 60 |
| IEQU.MI | 2023-07-20–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.71% | 13.35% | -7.91% | 50.23% | 82 |
| IEQU.MI | 2023-07-20–2026-12-28 | Uscita totale al primo rosso | 4.49% | 16.32% | -6.01% | 49.40% | 72 |
| IEQU.MI | 2023-07-20–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 0.54% | 1.87% | -10.10% | 40.84% | 74 |
| IEVL.MI | 2023-08-10–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.24% | 26.70% | -10.29% | 55.16% | 68 |
| IEVL.MI | 2023-08-10–2026-12-28 | Uscita totale al primo rosso | 7.90% | 29.34% | -9.54% | 52.43% | 69 |
| IEVL.MI | 2023-08-10–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.18% | 11.19% | -11.59% | 44.46% | 72 |
| INRG.MI | 2021-04-20–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.59% | 9.37% | -19.19% | 35.01% | 115 |
| INRG.MI | 2021-04-20–2026-12-28 | Uscita totale al primo rosso | -0.75% | -4.19% | -35.89% | 48.65% | 109 |
| INRG.MI | 2021-04-20–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.40% | -7.71% | -34.30% | 36.22% | 103 |
| IWMO.MI | 2023-08-18–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.74% | 32.54% | -14.11% | 48.79% | 65 |
| IWMO.MI | 2023-08-18–2026-12-28 | Uscita totale al primo rosso | 9.55% | 35.90% | -13.38% | 50.21% | 60 |
| IWMO.MI | 2023-08-18–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 9.11% | 34.06% | -9.17% | 43.60% | 55 |
| IWQU.MI | 2023-09-11–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.46% | 30.70% | -8.62% | 53.22% | 66 |
| IWQU.MI | 2023-09-11–2026-12-28 | Uscita totale al primo rosso | 7.19% | 25.72% | -9.47% | 52.52% | 58 |
| IWQU.MI | 2023-09-11–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.22% | 14.60% | -9.03% | 47.51% | 54 |
| IWVL.MI | 2023-08-23–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.22% | 26.28% | -10.96% | 52.04% | 65 |
| IWVL.MI | 2023-08-23–2026-12-28 | Uscita totale al primo rosso | 8.05% | 29.58% | -10.96% | 52.22% | 68 |
| IWVL.MI | 2023-08-23–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.10% | 21.94% | -6.86% | 44.85% | 62 |
| MCEU.PA | 2023-10-13–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.76% | 30.92% | -12.57% | 53.46% | 53 |
| MCEU.PA | 2023-10-13–2026-12-28 | Uscita totale al primo rosso | 9.56% | 34.05% | -6.99% | 52.02% | 50 |
| MCEU.PA | 2023-10-13–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.70% | 8.94% | -10.45% | 46.51% | 47 |
| QCEU.MI | 2024-05-07–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.38% | 9.19% | -7.61% | 43.17% | 55 |
| QCEU.MI | 2024-05-07–2026-12-28 | Uscita totale al primo rosso | 4.22% | 11.55% | -8.01% | 46.55% | 52 |
| QCEU.MI | 2024-05-07–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.15% | 3.06% | -6.74% | 35.70% | 52 |
| QDVA.DE | 2023-12-01–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.36% | 17.43% | -17.44% | 42.13% | 62 |
| QDVA.DE | 2023-12-01–2026-12-28 | Uscita totale al primo rosso | 9.07% | 30.60% | -16.16% | 45.23% | 58 |
| QDVA.DE | 2023-12-01–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 11.56% | 39.97% | -7.84% | 38.35% | 52 |
| QDVB.DE | 2023-12-01–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.33% | 20.78% | -6.17% | 46.84% | 58 |
| QDVB.DE | 2023-12-01–2026-12-28 | Uscita totale al primo rosso | 8.03% | 26.82% | -6.72% | 48.65% | 50 |
| QDVB.DE | 2023-12-01–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.95% | 12.65% | -6.80% | 44.42% | 50 |
| QDVE.DE | 2023-08-31–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 9.06% | 33.45% | -15.65% | 47.27% | 56 |
| QDVE.DE | 2023-08-31–2026-12-28 | Uscita totale al primo rosso | 11.70% | 44.48% | -16.43% | 50.51% | 55 |
| QDVE.DE | 2023-08-31–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 8.15% | 29.76% | -11.19% | 42.30% | 53 |
| QDVI.DE | 2023-12-01–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.31% | 27.80% | -10.90% | 44.77% | 65 |
| QDVI.DE | 2023-12-01–2026-12-28 | Uscita totale al primo rosso | 9.99% | 34.02% | -14.30% | 48.77% | 61 |
| QDVI.DE | 2023-12-01–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 8.66% | 29.10% | -9.12% | 39.16% | 57 |
| RBOT.MI | 2023-12-04–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.55% | 18.03% | -15.34% | 51.85% | 70 |
| RBOT.MI | 2023-12-04–2026-12-28 | Uscita totale al primo rosso | 5.34% | 17.29% | -21.92% | 50.55% | 61 |
| RBOT.MI | 2023-12-04–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.06% | 6.46% | -17.31% | 40.51% | 58 |
| SEME.MI | 2025-06-20–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 27.47% | 44.69% | -26.30% | 42.10% | 28 |
| SEME.MI | 2025-06-20–2026-12-28 | Uscita totale al primo rosso | 40.92% | 68.56% | -22.36% | 48.96% | 26 |
| SEME.MI | 2025-06-20–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 40.49% | 67.79% | -11.42% | 38.97% | 23 |
| SJPA.MI | 2022-02-02–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.82% | 25.92% | -12.77% | 51.01% | 98 |
| SJPA.MI | 2022-02-02–2026-12-28 | Uscita totale al primo rosso | 3.15% | 16.41% | -17.89% | 52.21% | 86 |
| SJPA.MI | 2022-02-02–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.26% | 6.35% | -15.96% | 43.70% | 93 |
| SMEA.MI | 2022-07-29–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.85% | 28.51% | -6.81% | 53.25% | 112 |
| SMEA.MI | 2022-07-29–2026-12-28 | Uscita totale al primo rosso | 7.29% | 36.45% | -7.56% | 53.38% | 97 |
| SMEA.MI | 2022-07-29–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.18% | 24.97% | -6.08% | 48.05% | 96 |
| SWDA.MI | 2021-12-29–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.41% | 36.40% | -7.65% | 49.96% | 107 |
| SWDA.MI | 2021-12-29–2026-12-28 | Uscita totale al primo rosso | 8.53% | 50.56% | -7.96% | 50.32% | 97 |
| SWDA.MI | 2021-12-29–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.82% | 32.64% | -8.20% | 44.14% | 88 |
| VCEU.MI | 2024-05-15–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.25% | 23.07% | -7.56% | 49.32% | 45 |
| VCEU.MI | 2024-05-15–2026-12-28 | Uscita totale al primo rosso | 9.38% | 26.47% | -7.56% | 50.38% | 46 |
| VCEU.MI | 2024-05-15–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.88% | 16.15% | -7.56% | 46.10% | 44 |
| XAIX.MI | 2025-04-16–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.56% | 11.41% | -15.47% | 49.65% | 38 |
| XAIX.MI | 2025-04-16–2026-12-28 | Uscita totale al primo rosso | 6.16% | 10.69% | -17.32% | 50.18% | 35 |
| XAIX.MI | 2025-04-16–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.33% | 4.00% | -12.56% | 38.52% | 33 |
| XDEM.MI | 2024-01-31–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.51% | 20.13% | -14.05% | 44.71% | 56 |
| XDEM.MI | 2024-01-31–2026-12-28 | Uscita totale al primo rosso | 6.56% | 20.28% | -13.40% | 45.98% | 49 |
| XDEM.MI | 2024-01-31–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 7.75% | 24.24% | -9.19% | 40.52% | 46 |
| XDEV.MI | 2023-10-16–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 11.95% | 43.53% | -8.04% | 49.60% | 60 |
| XDEV.MI | 2023-10-16–2026-12-28 | Uscita totale al primo rosso | 11.44% | 41.43% | -9.58% | 52.08% | 61 |
| XDEV.MI | 2023-10-16–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 10.68% | 38.35% | -5.59% | 46.84% | 56 |
| XDWH.MI | 2023-10-03–2026-12-28 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.89% | 24.08% | -8.82% | 48.47% | 72 |
| XDWH.MI | 2023-10-03–2026-12-28 | Uscita totale al primo rosso | 3.11% | 10.41% | -12.94% | 47.37% | 65 |
| XDWH.MI | 2023-10-03–2026-12-28 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.33% | 18.29% | -7.33% | 39.15% | 69 |

## Protocollo prospettico

Le tre regole restano congelate. Si registrano segnali, prezzi di esecuzione, posizione residua e P&L di ciascuna regola in modalità shadow. Nessuna regola viene promossa sulla base di questo holdout esplorativo.
