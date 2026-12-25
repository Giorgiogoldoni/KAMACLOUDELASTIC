# KAMA Cloud Elastic 2.0 — holdout cronologico esplorativo

Split per ETF: primo 70% delle barre per warm-up, ultimo 30% come test. Il portafoglio test parte da liquidità al cutoff; i dati precedenti servono solo al warm-up degli indicatori. Sono inclusi ETF con almeno 260 barre in entrambi i segmenti.

**Avvertenza:** non è un test indipendente cieco: l'analisi precedente aveva già esaminato i risultati sull'intera storia. È un controllo cronologico esplorativo, non una validazione fuori campione definitiva. La validazione indipendente sarà prospettica, con regole congelate.

| Politica | ETF | CAGR medio | CAGR mediano | Rendimento totale medio | Drawdown medio | Esposizione media | Operazioni medie |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 29 | 7.41% | 6.59% | 24.46% | -12.44% | 48.76% | 73.1 |
| Uscita totale al primo rosso | 29 | 7.88% | 7.38% | 25.80% | -13.78% | 50.20% | 67.2 |
| 50% al primo rosso + 50% dopo 3 sedute rosse | 29 | 5.95% | 4.25% | 18.02% | -11.55% | 42.09% | 65.2 |

## Risultati per ETF

| ETF | Periodo test | Policy | CAGR | Rendimento | Drawdown | Esposizione | Operazioni |
|---|---|---|---:|---:|---:|---:|---:|
| CIBR.MI | 2024-12-19–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 17.39% | 37.95% | -12.97% | 42.84% | 44 |
| CIBR.MI | 2024-12-19–2026-12-22 | Uscita totale al primo rosso | 14.99% | 32.36% | -14.65% | 47.66% | 43 |
| CIBR.MI | 2024-12-19–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 13.78% | 29.57% | -11.63% | 37.23% | 40 |
| CSPXJ.MI | 2022-01-18–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.13% | 5.71% | -14.45% | 48.36% | 112 |
| CSPXJ.MI | 2022-01-18–2026-12-22 | Uscita totale al primo rosso | 1.15% | 5.81% | -13.21% | 49.46% | 100 |
| CSPXJ.MI | 2022-01-18–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.28% | -6.17% | -15.94% | 39.18% | 98 |
| CSSPX.MI | 2022-02-03–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.91% | 32.38% | -7.51% | 48.83% | 112 |
| CSSPX.MI | 2022-02-03–2026-12-22 | Uscita totale al primo rosso | 7.17% | 40.21% | -9.04% | 51.37% | 104 |
| CSSPX.MI | 2022-02-03–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.11% | 21.75% | -10.54% | 43.26% | 98 |
| EIMI.MI | 2023-04-14–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.64% | 31.23% | -16.53% | 53.27% | 89 |
| EIMI.MI | 2023-04-14–2026-12-22 | Uscita totale al primo rosso | 9.15% | 38.15% | -13.34% | 51.26% | 79 |
| EIMI.MI | 2023-04-14–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.99% | 28.30% | -10.71% | 47.72% | 77 |
| HMCH.MI | 2024-08-05–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.07% | 17.66% | -16.24% | 47.75% | 50 |
| HMCH.MI | 2024-08-05–2026-12-22 | Uscita totale al primo rosso | 1.41% | 3.39% | -26.31% | 50.42% | 41 |
| HMCH.MI | 2024-08-05–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.03% | 9.86% | -21.57% | 32.08% | 45 |
| IAPD.MI | 2021-04-20–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.07% | 25.43% | -11.42% | 51.47% | 154 |
| IAPD.MI | 2021-04-20–2026-12-22 | Uscita totale al primo rosso | 3.45% | 21.20% | -12.06% | 50.05% | 140 |
| IAPD.MI | 2021-04-20–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.32% | 13.89% | -13.99% | 41.30% | 142 |
| IEMO.MI | 2023-08-11–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.68% | 20.44% | -15.51% | 53.27% | 68 |
| IEMO.MI | 2023-08-11–2026-12-22 | Uscita totale al primo rosso | 3.78% | 13.29% | -17.19% | 51.97% | 64 |
| IEMO.MI | 2023-08-11–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 0.25% | 0.85% | -15.98% | 45.44% | 63 |
| IEQU.MI | 2023-07-18–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.36% | 12.02% | -7.91% | 51.44% | 81 |
| IEQU.MI | 2023-07-18–2026-12-22 | Uscita totale al primo rosso | 3.83% | 13.76% | -7.53% | 50.43% | 72 |
| IEQU.MI | 2023-07-18–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | -0.01% | -0.03% | -10.10% | 41.96% | 73 |
| IEVL.MI | 2023-08-08–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.33% | 26.95% | -10.29% | 55.08% | 67 |
| IEVL.MI | 2023-08-08–2026-12-22 | Uscita totale al primo rosso | 7.99% | 29.60% | -9.54% | 52.32% | 67 |
| IEVL.MI | 2023-08-08–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.26% | 11.42% | -11.59% | 44.34% | 70 |
| INRG.MI | 2021-04-16–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.59% | 9.37% | -19.19% | 35.03% | 115 |
| INRG.MI | 2021-04-16–2026-12-22 | Uscita totale al primo rosso | -0.86% | -4.77% | -35.89% | 48.58% | 109 |
| INRG.MI | 2021-04-16–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.51% | -8.26% | -34.30% | 36.14% | 103 |
| IWMO.MI | 2023-08-16–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.67% | 32.12% | -14.11% | 48.67% | 65 |
| IWMO.MI | 2023-08-16–2026-12-22 | Uscita totale al primo rosso | 9.48% | 35.47% | -13.38% | 50.09% | 60 |
| IWMO.MI | 2023-08-16–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 9.04% | 33.64% | -9.17% | 43.48% | 55 |
| IWQU.MI | 2023-09-07–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.28% | 29.94% | -8.62% | 53.04% | 65 |
| IWQU.MI | 2023-09-07–2026-12-22 | Uscita totale al primo rosso | 7.01% | 25.00% | -9.47% | 52.35% | 57 |
| IWQU.MI | 2023-09-07–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.25% | 14.70% | -9.03% | 47.50% | 53 |
| IWVL.MI | 2023-08-21–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.32% | 26.61% | -10.96% | 52.04% | 64 |
| IWVL.MI | 2023-08-21–2026-12-22 | Uscita totale al primo rosso | 8.08% | 29.59% | -10.96% | 52.04% | 67 |
| IWVL.MI | 2023-08-21–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.13% | 21.95% | -6.86% | 44.67% | 61 |
| MCEU.PA | 2023-10-11–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.87% | 31.24% | -12.57% | 53.52% | 53 |
| MCEU.PA | 2023-10-11–2026-12-22 | Uscita totale al primo rosso | 9.44% | 33.45% | -6.99% | 51.90% | 50 |
| MCEU.PA | 2023-10-11–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.71% | 8.94% | -10.45% | 46.57% | 47 |
| QCEU.MI | 2024-05-03–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.46% | 9.39% | -8.01% | 48.27% | 53 |
| QCEU.MI | 2024-05-03–2026-12-22 | Uscita totale al primo rosso | 4.33% | 11.84% | -8.01% | 50.68% | 52 |
| QCEU.MI | 2024-05-03–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.46% | 3.91% | -7.06% | 39.96% | 53 |
| QDVA.DE | 2023-11-29–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.38% | 17.43% | -17.44% | 42.18% | 62 |
| QDVA.DE | 2023-11-29–2026-12-22 | Uscita totale al primo rosso | 9.11% | 30.60% | -16.16% | 45.28% | 58 |
| QDVA.DE | 2023-11-29–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 11.60% | 39.97% | -7.84% | 38.40% | 52 |
| QDVB.DE | 2023-11-29–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.16% | 20.10% | -6.17% | 46.64% | 57 |
| QDVB.DE | 2023-11-29–2026-12-22 | Uscita totale al primo rosso | 7.86% | 26.10% | -6.72% | 48.45% | 49 |
| QDVB.DE | 2023-11-29–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.03% | 12.86% | -6.80% | 44.41% | 49 |
| QDVE.DE | 2023-08-29–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.50% | 31.06% | -15.65% | 48.39% | 59 |
| QDVE.DE | 2023-08-29–2026-12-22 | Uscita totale al primo rosso | 10.83% | 40.65% | -16.43% | 51.40% | 57 |
| QDVE.DE | 2023-08-29–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 7.24% | 26.06% | -11.19% | 42.65% | 54 |
| QDVI.DE | 2023-11-29–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.47% | 28.27% | -10.90% | 44.57% | 64 |
| QDVI.DE | 2023-11-29–2026-12-22 | Uscita totale al primo rosso | 10.16% | 34.51% | -14.30% | 48.58% | 60 |
| QDVI.DE | 2023-11-29–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 8.83% | 29.58% | -9.12% | 38.95% | 56 |
| RBOT.MI | 2023-11-30–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.53% | 17.91% | -15.34% | 51.72% | 70 |
| RBOT.MI | 2023-11-30–2026-12-22 | Uscita totale al primo rosso | 5.13% | 16.54% | -21.92% | 50.42% | 61 |
| RBOT.MI | 2023-11-30–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.06% | 6.46% | -17.31% | 40.56% | 58 |
| SEME.MI | 2025-06-18–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 27.69% | 44.69% | -26.30% | 42.21% | 28 |
| SEME.MI | 2025-06-18–2026-12-22 | Uscita totale al primo rosso | 40.87% | 67.85% | -22.36% | 48.69% | 26 |
| SEME.MI | 2025-06-18–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 40.84% | 67.79% | -11.42% | 39.07% | 23 |
| SJPA.MI | 2022-01-31–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.62% | 24.73% | -12.77% | 51.29% | 97 |
| SJPA.MI | 2022-01-31–2026-12-22 | Uscita totale al primo rosso | 2.95% | 15.30% | -17.89% | 52.50% | 85 |
| SJPA.MI | 2022-01-31–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.17% | 5.86% | -15.96% | 44.10% | 92 |
| SMEA.MI | 2022-07-27–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.91% | 28.76% | -6.81% | 53.18% | 111 |
| SMEA.MI | 2022-07-27–2026-12-22 | Uscita totale al primo rosso | 7.38% | 36.83% | -7.56% | 53.32% | 96 |
| SMEA.MI | 2022-07-27–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.26% | 25.32% | -6.08% | 47.98% | 95 |
| SWDA.MI | 2021-12-27–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.30% | 29.39% | -9.21% | 49.21% | 109 |
| SWDA.MI | 2021-12-27–2026-12-22 | Uscita totale al primo rosso | 7.83% | 45.62% | -7.96% | 50.83% | 98 |
| SWDA.MI | 2021-12-27–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.82% | 26.44% | -8.20% | 43.14% | 88 |
| VCEU.MI | 2024-05-13–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.36% | 23.30% | -7.56% | 49.28% | 44 |
| VCEU.MI | 2024-05-13–2026-12-22 | Uscita totale al primo rosso | 9.46% | 26.58% | -7.56% | 50.23% | 45 |
| VCEU.MI | 2024-05-13–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.08% | 16.65% | -7.56% | 46.17% | 43 |
| XAIX.MI | 2025-04-14–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.59% | 11.38% | -15.47% | 49.65% | 37 |
| XAIX.MI | 2025-04-14–2026-12-22 | Uscita totale al primo rosso | 6.18% | 10.66% | -17.32% | 50.18% | 34 |
| XAIX.MI | 2025-04-14–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.33% | 3.97% | -12.56% | 38.50% | 32 |
| XDEM.MI | 2024-01-29–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.41% | 19.73% | -14.05% | 44.57% | 56 |
| XDEM.MI | 2024-01-29–2026-12-22 | Uscita totale al primo rosso | 6.46% | 19.88% | -13.40% | 45.83% | 49 |
| XDEM.MI | 2024-01-29–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 7.66% | 23.82% | -9.19% | 40.37% | 46 |
| XDEV.MI | 2023-10-12–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 11.35% | 40.99% | -8.04% | 50.03% | 62 |
| XDEV.MI | 2023-10-12–2026-12-22 | Uscita totale al primo rosso | 10.76% | 38.63% | -9.58% | 52.26% | 62 |
| XDEV.MI | 2023-10-12–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 10.03% | 35.71% | -5.47% | 46.59% | 56 |
| XDWH.MI | 2023-09-29–2026-12-22 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.68% | 23.23% | -8.82% | 48.19% | 71 |
| XDWH.MI | 2023-09-29–2026-12-22 | Uscita totale al primo rosso | 3.00% | 10.01% | -12.94% | 47.12% | 64 |
| XDWH.MI | 2023-09-29–2026-12-22 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.22% | 17.86% | -7.33% | 38.90% | 68 |

## Protocollo prospettico

Le tre regole restano congelate. Si registrano segnali, prezzi di esecuzione, posizione residua e P&L di ciascuna regola in modalità shadow. Nessuna regola viene promossa sulla base di questo holdout esplorativo.
