# KAMA Cloud Elastic 2.0 — holdout cronologico esplorativo

Split per ETF: primo 70% delle barre per warm-up, ultimo 30% come test. Il portafoglio test parte da liquidità al cutoff; i dati precedenti servono solo al warm-up degli indicatori. Sono inclusi ETF con almeno 260 barre in entrambi i segmenti.

**Avvertenza:** non è un test indipendente cieco: l'analisi precedente aveva già esaminato i risultati sull'intera storia. È un controllo cronologico esplorativo, non una validazione fuori campione definitiva. La validazione indipendente sarà prospettica, con regole congelate.

| Politica | ETF | CAGR medio | CAGR mediano | Rendimento totale medio | Drawdown medio | Esposizione media | Operazioni medie |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 31 | 7.37% | 6.59% | 24.13% | -12.03% | 48.32% | 70.5 |
| Uscita totale al primo rosso | 31 | 7.77% | 7.23% | 25.41% | -13.36% | 49.65% | 65.0 |
| 50% al primo rosso + 50% dopo 3 sedute rosse | 31 | 5.78% | 4.14% | 17.66% | -11.31% | 41.69% | 63.0 |

## Risultati per ETF

| ETF | Periodo test | Policy | CAGR | Rendimento | Drawdown | Esposizione | Operazioni |
|---|---|---|---:|---:|---:|---:|---:|
| CIBR.MI | 2024-12-27–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 19.57% | 43.07% | -12.97% | 43.15% | 44 |
| CIBR.MI | 2024-12-27–2026-12-29 | Uscita totale al primo rosso | 17.13% | 37.28% | -14.65% | 47.97% | 43 |
| CIBR.MI | 2024-12-27–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 15.89% | 34.39% | -11.63% | 37.55% | 40 |
| CSPXJ.MI | 2022-01-21–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.30% | 6.61% | -14.45% | 48.48% | 113 |
| CSPXJ.MI | 2022-01-21–2026-12-29 | Uscita totale al primo rosso | 1.35% | 6.84% | -13.21% | 49.58% | 101 |
| CSPXJ.MI | 2022-01-21–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.24% | -5.99% | -15.94% | 39.15% | 99 |
| CSSPX.MI | 2022-02-07–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.97% | 32.80% | -7.51% | 48.99% | 113 |
| CSSPX.MI | 2022-02-07–2026-12-29 | Uscita totale al primo rosso | 7.23% | 40.66% | -9.04% | 51.53% | 105 |
| CSSPX.MI | 2022-02-07–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.07% | 21.52% | -10.54% | 43.27% | 99 |
| EIMI.MI | 2023-04-18–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.60% | 31.11% | -16.53% | 53.37% | 89 |
| EIMI.MI | 2023-04-18–2026-12-29 | Uscita totale al primo rosso | 9.10% | 38.02% | -13.34% | 51.36% | 79 |
| EIMI.MI | 2023-04-18–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.94% | 28.18% | -10.71% | 47.83% | 77 |
| HMCH.MI | 2024-08-08–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.17% | 17.99% | -16.24% | 46.80% | 50 |
| HMCH.MI | 2024-08-08–2026-12-29 | Uscita totale al primo rosso | 1.52% | 3.68% | -26.31% | 49.46% | 41 |
| HMCH.MI | 2024-08-08–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.14% | 10.17% | -21.57% | 31.16% | 45 |
| IAPD.MI | 2021-04-22–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.32% | 27.19% | -11.42% | 51.59% | 155 |
| IAPD.MI | 2021-04-22–2026-12-29 | Uscita totale al primo rosso | 3.77% | 23.39% | -12.06% | 50.19% | 142 |
| IAPD.MI | 2021-04-22–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.49% | 14.98% | -13.99% | 41.35% | 144 |
| IEMO.MI | 2023-08-17–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.65% | 20.33% | -15.51% | 52.94% | 66 |
| IEMO.MI | 2023-08-17–2026-12-29 | Uscita totale al primo rosso | 4.07% | 14.37% | -17.19% | 51.91% | 62 |
| IEMO.MI | 2023-08-17–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 0.39% | 1.33% | -15.98% | 45.88% | 60 |
| IEQU.MI | 2023-07-20–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.81% | 13.76% | -7.91% | 50.29% | 82 |
| IEQU.MI | 2023-07-20–2026-12-29 | Uscita totale al primo rosso | 4.60% | 16.74% | -6.01% | 49.45% | 72 |
| IEQU.MI | 2023-07-20–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 0.64% | 2.24% | -10.10% | 40.91% | 74 |
| IEVL.MI | 2023-08-10–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.34% | 27.13% | -10.29% | 55.18% | 68 |
| IEVL.MI | 2023-08-10–2026-12-29 | Uscita totale al primo rosso | 8.00% | 29.77% | -9.54% | 52.46% | 69 |
| IEVL.MI | 2023-08-10–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.28% | 11.56% | -11.59% | 44.50% | 72 |
| INRG.MI | 2021-04-21–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.59% | 9.37% | -19.19% | 35.01% | 115 |
| INRG.MI | 2021-04-21–2026-12-29 | Uscita totale al primo rosso | -0.78% | -4.33% | -35.89% | 48.69% | 109 |
| INRG.MI | 2021-04-21–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.43% | -7.84% | -34.30% | 36.26% | 103 |
| IWMO.MI | 2023-08-21–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.81% | 32.78% | -14.11% | 48.85% | 65 |
| IWMO.MI | 2023-08-21–2026-12-29 | Uscita totale al primo rosso | 9.63% | 36.14% | -13.38% | 50.27% | 60 |
| IWMO.MI | 2023-08-21–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 9.18% | 34.30% | -9.17% | 43.66% | 55 |
| IWQU.MI | 2023-09-12–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.40% | 30.44% | -8.62% | 53.34% | 66 |
| IWQU.MI | 2023-09-12–2026-12-29 | Uscita totale al primo rosso | 7.13% | 25.48% | -9.47% | 52.64% | 58 |
| IWQU.MI | 2023-09-12–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.19% | 14.49% | -9.03% | 47.57% | 54 |
| IWVL.MI | 2023-08-24–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.23% | 26.32% | -10.96% | 52.10% | 65 |
| IWVL.MI | 2023-08-24–2026-12-29 | Uscita totale al primo rosso | 8.07% | 29.67% | -10.96% | 52.34% | 68 |
| IWVL.MI | 2023-08-24–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.12% | 22.02% | -6.86% | 44.97% | 62 |
| MCEU.PA | 2023-10-16–2026-12-30 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.72% | 30.72% | -12.57% | 53.51% | 54 |
| MCEU.PA | 2023-10-16–2026-12-30 | Uscita totale al primo rosso | 9.52% | 33.87% | -6.99% | 52.20% | 51 |
| MCEU.PA | 2023-10-16–2026-12-30 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.66% | 8.77% | -10.45% | 46.58% | 48 |
| QCEU.MI | 2024-05-08–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.53% | 9.59% | -7.61% | 43.32% | 55 |
| QCEU.MI | 2024-05-08–2026-12-29 | Uscita totale al primo rosso | 4.37% | 11.96% | -8.01% | 46.70% | 52 |
| QCEU.MI | 2024-05-08–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.29% | 3.44% | -6.74% | 35.85% | 52 |
| QDVA.DE | 2023-12-04–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.37% | 17.43% | -17.44% | 42.13% | 62 |
| QDVA.DE | 2023-12-04–2026-12-29 | Uscita totale al primo rosso | 9.09% | 30.60% | -16.16% | 45.23% | 58 |
| QDVA.DE | 2023-12-04–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 11.58% | 39.97% | -7.84% | 38.35% | 52 |
| QDVB.DE | 2023-12-04–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.55% | 21.49% | -6.17% | 46.97% | 58 |
| QDVB.DE | 2023-12-04–2026-12-29 | Uscita totale al primo rosso | 8.25% | 27.56% | -6.72% | 48.77% | 50 |
| QDVB.DE | 2023-12-04–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.06% | 12.98% | -6.80% | 44.48% | 50 |
| QDVE.DE | 2023-09-01–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 9.06% | 33.45% | -15.65% | 47.27% | 56 |
| QDVE.DE | 2023-09-01–2026-12-29 | Uscita totale al primo rosso | 11.83% | 45.07% | -16.43% | 50.56% | 55 |
| QDVE.DE | 2023-09-01–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 8.15% | 29.76% | -11.19% | 42.30% | 53 |
| QDVI.DE | 2023-12-04–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.45% | 28.28% | -10.90% | 44.90% | 65 |
| QDVI.DE | 2023-12-04–2026-12-29 | Uscita totale al primo rosso | 10.14% | 34.52% | -14.30% | 48.90% | 61 |
| QDVI.DE | 2023-12-04–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 8.81% | 29.59% | -9.12% | 39.29% | 57 |
| RBOT.MI | 2023-12-05–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.60% | 18.19% | -15.34% | 51.91% | 70 |
| RBOT.MI | 2023-12-05–2026-12-29 | Uscita totale al primo rosso | 5.39% | 17.45% | -21.92% | 50.62% | 61 |
| RBOT.MI | 2023-12-05–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.06% | 6.46% | -17.31% | 40.51% | 58 |
| SEME.MI | 2025-06-23–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 27.58% | 44.69% | -26.30% | 42.10% | 28 |
| SEME.MI | 2025-06-23–2026-12-29 | Uscita totale al primo rosso | 40.63% | 67.73% | -22.36% | 49.09% | 26 |
| SEME.MI | 2025-06-23–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 40.66% | 67.79% | -11.42% | 38.97% | 23 |
| SJPA.MI | 2022-02-03–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.91% | 26.51% | -12.77% | 51.09% | 98 |
| SJPA.MI | 2022-02-03–2026-12-29 | Uscita totale al primo rosso | 3.25% | 16.95% | -17.89% | 52.29% | 86 |
| SJPA.MI | 2022-02-03–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.31% | 6.60% | -15.96% | 43.74% | 93 |
| SMEA.MI | 2022-08-01–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.90% | 28.75% | -6.81% | 53.32% | 112 |
| SMEA.MI | 2022-08-01–2026-12-29 | Uscita totale al primo rosso | 7.34% | 36.69% | -7.56% | 53.45% | 97 |
| SMEA.MI | 2022-08-01–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.23% | 25.20% | -6.08% | 48.12% | 96 |
| SWDA.MI | 2021-12-29–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.40% | 36.36% | -7.65% | 50.00% | 107 |
| SWDA.MI | 2021-12-29–2026-12-29 | Uscita totale al primo rosso | 8.52% | 50.52% | -7.96% | 50.36% | 97 |
| SWDA.MI | 2021-12-29–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.81% | 32.62% | -8.20% | 44.14% | 88 |
| VCEU.MI | 2024-05-16–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.26% | 23.12% | -7.56% | 49.43% | 46 |
| VCEU.MI | 2024-05-16–2026-12-29 | Uscita totale al primo rosso | 9.44% | 26.65% | -7.56% | 50.53% | 47 |
| VCEU.MI | 2024-05-16–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.86% | 16.08% | -7.56% | 46.18% | 45 |
| WS5X.MI | 2025-07-16–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.98% | 7.32% | -6.25% | 45.65% | 27 |
| WS5X.MI | 2025-07-16–2026-12-29 | Uscita totale al primo rosso | 4.62% | 6.78% | -7.22% | 45.58% | 24 |
| WS5X.MI | 2025-07-16–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.47% | 5.08% | -6.85% | 40.62% | 24 |
| WSPX.MI | 2025-07-15–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 2.05% | 3.00% | -7.68% | 43.55% | 30 |
| WSPX.MI | 2025-07-15–2026-12-29 | Uscita totale al primo rosso | -0.08% | -0.12% | -8.91% | 41.03% | 30 |
| WSPX.MI | 2025-07-15–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | -2.79% | -4.04% | -9.11% | 34.04% | 27 |
| XAIX.MI | 2025-04-16–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.73% | 11.73% | -15.47% | 49.65% | 38 |
| XAIX.MI | 2025-04-16–2026-12-29 | Uscita totale al primo rosso | 6.33% | 11.01% | -17.32% | 50.18% | 35 |
| XAIX.MI | 2025-04-16–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.51% | 4.30% | -12.56% | 38.55% | 33 |
| XDEM.MI | 2024-01-31–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.59% | 20.40% | -14.05% | 44.72% | 56 |
| XDEM.MI | 2024-01-31–2026-12-29 | Uscita totale al primo rosso | 6.63% | 20.55% | -13.40% | 45.98% | 49 |
| XDEM.MI | 2024-01-31–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 7.83% | 24.52% | -9.19% | 40.53% | 46 |
| XDEV.MI | 2023-10-17–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 11.96% | 43.57% | -8.04% | 49.66% | 60 |
| XDEV.MI | 2023-10-17–2026-12-29 | Uscita totale al primo rosso | 11.46% | 41.51% | -9.58% | 52.20% | 61 |
| XDEV.MI | 2023-10-17–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 10.69% | 38.43% | -5.59% | 46.96% | 56 |
| XDWH.MI | 2023-10-04–2026-12-29 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.99% | 24.44% | -8.82% | 48.59% | 72 |
| XDWH.MI | 2023-10-04–2026-12-29 | Uscita totale al primo rosso | 3.20% | 10.73% | -12.94% | 47.49% | 65 |
| XDWH.MI | 2023-10-04–2026-12-29 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.42% | 18.63% | -7.33% | 39.28% | 69 |

## Protocollo prospettico

Le tre regole restano congelate. Si registrano segnali, prezzi di esecuzione, posizione residua e P&L di ciascuna regola in modalità shadow. Nessuna regola viene promossa sulla base di questo holdout esplorativo.
