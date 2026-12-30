# KAMA Cloud Elastic 2.0 — holdout cronologico esplorativo

Split per ETF: primo 70% delle barre per warm-up, ultimo 30% come test. Il portafoglio test parte da liquidità al cutoff; i dati precedenti servono solo al warm-up degli indicatori. Sono inclusi ETF con almeno 260 barre in entrambi i segmenti.

**Avvertenza:** non è un test indipendente cieco: l'analisi precedente aveva già esaminato i risultati sull'intera storia. È un controllo cronologico esplorativo, non una validazione fuori campione definitiva. La validazione indipendente sarà prospettica, con regole congelate.

| Politica | ETF | CAGR medio | CAGR mediano | Rendimento totale medio | Drawdown medio | Esposizione media | Operazioni medie |
|---|---:|---:|---:|---:|---:|---:|---:|
| 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 31 | 7.24% | 6.44% | 23.55% | -12.08% | 48.18% | 70.0 |
| Uscita totale al primo rosso | 31 | 7.64% | 7.26% | 24.86% | -13.36% | 49.50% | 64.5 |
| 50% al primo rosso + 50% dopo 3 sedute rosse | 31 | 5.66% | 4.10% | 17.19% | -11.31% | 41.55% | 62.5 |

## Risultati per ETF

| ETF | Periodo test | Policy | CAGR | Rendimento | Drawdown | Esposizione | Operazioni |
|---|---|---|---:|---:|---:|---:|---:|
| CIBR.MI | 2024-12-23–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 17.48% | 37.98% | -12.97% | 43.04% | 44 |
| CIBR.MI | 2024-12-23–2026-12-23 | Uscita totale al primo rosso | 15.07% | 32.39% | -14.65% | 47.86% | 43 |
| CIBR.MI | 2024-12-23–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 13.85% | 29.60% | -11.63% | 37.43% | 40 |
| CSPXJ.MI | 2022-01-20–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.27% | 6.39% | -14.45% | 48.44% | 113 |
| CSPXJ.MI | 2022-01-20–2026-12-23 | Uscita totale al primo rosso | 1.31% | 6.62% | -13.21% | 49.54% | 101 |
| CSPXJ.MI | 2022-01-20–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.25% | -5.99% | -15.94% | 39.18% | 99 |
| CSSPX.MI | 2022-02-04–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.01% | 32.94% | -7.51% | 48.87% | 112 |
| CSSPX.MI | 2022-02-04–2026-12-23 | Uscita totale al primo rosso | 7.26% | 40.80% | -9.04% | 51.41% | 104 |
| CSSPX.MI | 2022-02-04–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.10% | 21.69% | -10.54% | 43.22% | 98 |
| EIMI.MI | 2023-04-17–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.52% | 30.65% | -16.53% | 53.32% | 89 |
| EIMI.MI | 2023-04-17–2026-12-23 | Uscita totale al primo rosso | 9.03% | 37.54% | -13.34% | 51.31% | 79 |
| EIMI.MI | 2023-04-17–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.87% | 27.73% | -10.71% | 47.78% | 77 |
| HMCH.MI | 2024-08-07–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.94% | 17.28% | -16.24% | 46.71% | 50 |
| HMCH.MI | 2024-08-07–2026-12-23 | Uscita totale al primo rosso | 1.28% | 3.06% | -26.31% | 49.38% | 41 |
| HMCH.MI | 2024-08-07–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.90% | 9.51% | -21.57% | 31.04% | 45 |
| IAPD.MI | 2021-04-21–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.23% | 26.52% | -11.42% | 51.52% | 154 |
| IAPD.MI | 2021-04-21–2026-12-23 | Uscita totale al primo rosso | 3.68% | 22.74% | -12.06% | 50.12% | 141 |
| IAPD.MI | 2021-04-21–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.50% | 15.03% | -13.99% | 41.34% | 143 |
| IEMO.MI | 2023-08-16–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.67% | 20.33% | -15.51% | 53.00% | 66 |
| IEMO.MI | 2023-08-16–2026-12-23 | Uscita totale al primo rosso | 4.04% | 14.20% | -17.19% | 51.86% | 62 |
| IEMO.MI | 2023-08-16–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 0.40% | 1.33% | -15.98% | 45.94% | 60 |
| IEQU.MI | 2023-07-19–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.89% | 13.99% | -7.91% | 50.12% | 82 |
| IEQU.MI | 2023-07-19–2026-12-23 | Uscita totale al primo rosso | 4.68% | 16.98% | -6.01% | 49.28% | 72 |
| IEQU.MI | 2023-07-19–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 0.71% | 2.44% | -10.10% | 40.73% | 74 |
| IEVL.MI | 2023-08-09–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.29% | 26.80% | -10.29% | 55.07% | 67 |
| IEVL.MI | 2023-08-09–2026-12-23 | Uscita totale al primo rosso | 7.95% | 29.44% | -9.54% | 52.34% | 68 |
| IEVL.MI | 2023-08-09–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.22% | 11.28% | -11.59% | 44.37% | 71 |
| INRG.MI | 2021-04-20–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 1.59% | 9.37% | -19.19% | 35.03% | 115 |
| INRG.MI | 2021-04-20–2026-12-23 | Uscita totale al primo rosso | -0.79% | -4.38% | -35.89% | 48.65% | 109 |
| INRG.MI | 2021-04-20–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | -1.44% | -7.88% | -34.30% | 36.21% | 103 |
| IWMO.MI | 2023-08-17–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.68% | 32.18% | -14.11% | 48.73% | 65 |
| IWMO.MI | 2023-08-17–2026-12-23 | Uscita totale al primo rosso | 9.50% | 35.53% | -13.38% | 50.15% | 60 |
| IWMO.MI | 2023-08-17–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 9.05% | 33.70% | -9.17% | 43.54% | 55 |
| IWQU.MI | 2023-09-11–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.47% | 30.61% | -8.62% | 53.16% | 65 |
| IWQU.MI | 2023-09-11–2026-12-23 | Uscita totale al primo rosso | 7.20% | 25.64% | -9.47% | 52.47% | 57 |
| IWQU.MI | 2023-09-11–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.25% | 14.63% | -9.03% | 47.50% | 53 |
| IWVL.MI | 2023-08-22–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 7.30% | 26.49% | -10.96% | 51.98% | 64 |
| IWVL.MI | 2023-08-22–2026-12-23 | Uscita totale al primo rosso | 8.13% | 29.79% | -10.96% | 52.10% | 67 |
| IWVL.MI | 2023-08-22–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 6.17% | 22.13% | -6.86% | 44.73% | 61 |
| MCEU.PA | 2023-10-12–2026-12-24 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.78% | 30.92% | -12.57% | 53.46% | 53 |
| MCEU.PA | 2023-10-12–2026-12-24 | Uscita totale al primo rosso | 9.60% | 34.08% | -6.99% | 51.96% | 50 |
| MCEU.PA | 2023-10-12–2026-12-24 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.71% | 8.94% | -10.45% | 46.51% | 47 |
| QCEU.MI | 2024-05-06–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 3.43% | 9.29% | -7.61% | 43.02% | 54 |
| QCEU.MI | 2024-05-06–2026-12-23 | Uscita totale al primo rosso | 4.28% | 11.65% | -8.01% | 46.40% | 51 |
| QCEU.MI | 2024-05-06–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.19% | 3.15% | -6.74% | 35.55% | 51 |
| QDVA.DE | 2023-11-30–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.38% | 17.43% | -17.44% | 42.13% | 62 |
| QDVA.DE | 2023-11-30–2026-12-23 | Uscita totale al primo rosso | 9.11% | 30.60% | -16.16% | 45.23% | 58 |
| QDVA.DE | 2023-11-30–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 11.60% | 39.97% | -7.84% | 38.35% | 52 |
| QDVB.DE | 2023-11-30–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.35% | 20.77% | -6.17% | 46.71% | 57 |
| QDVB.DE | 2023-11-30–2026-12-23 | Uscita totale al primo rosso | 8.06% | 26.80% | -6.72% | 48.52% | 49 |
| QDVB.DE | 2023-11-30–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.98% | 12.70% | -6.80% | 44.35% | 49 |
| QDVE.DE | 2023-08-31–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 9.10% | 33.45% | -15.65% | 47.32% | 56 |
| QDVE.DE | 2023-08-31–2026-12-23 | Uscita totale al primo rosso | 11.65% | 44.06% | -16.43% | 50.51% | 55 |
| QDVE.DE | 2023-08-31–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 8.18% | 29.76% | -11.19% | 42.35% | 53 |
| QDVI.DE | 2023-11-30–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.46% | 28.25% | -10.90% | 44.65% | 64 |
| QDVI.DE | 2023-11-30–2026-12-23 | Uscita totale al primo rosso | 10.15% | 34.49% | -14.30% | 48.65% | 60 |
| QDVI.DE | 2023-11-30–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 8.82% | 29.56% | -9.12% | 39.03% | 56 |
| RBOT.MI | 2023-12-04–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.48% | 17.70% | -15.34% | 51.85% | 70 |
| RBOT.MI | 2023-12-04–2026-12-23 | Uscita totale al primo rosso | 5.27% | 16.96% | -21.92% | 50.55% | 61 |
| RBOT.MI | 2023-12-04–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.07% | 6.46% | -17.31% | 40.56% | 58 |
| SEME.MI | 2025-06-19–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 27.69% | 44.69% | -26.30% | 42.10% | 28 |
| SEME.MI | 2025-06-19–2026-12-23 | Uscita totale al primo rosso | 40.91% | 67.92% | -22.36% | 48.83% | 26 |
| SEME.MI | 2025-06-19–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 40.84% | 67.79% | -11.42% | 38.97% | 23 |
| SJPA.MI | 2022-02-01–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 4.68% | 25.06% | -12.77% | 50.93% | 97 |
| SJPA.MI | 2022-02-01–2026-12-23 | Uscita totale al primo rosso | 3.01% | 15.61% | -17.89% | 52.13% | 85 |
| SJPA.MI | 2022-02-01–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 1.24% | 6.20% | -15.96% | 43.66% | 92 |
| SMEA.MI | 2022-07-28–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.90% | 28.73% | -6.81% | 53.18% | 111 |
| SMEA.MI | 2022-07-28–2026-12-23 | Uscita totale al primo rosso | 7.35% | 36.68% | -7.56% | 53.32% | 96 |
| SMEA.MI | 2022-07-28–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.23% | 25.18% | -6.08% | 47.98% | 95 |
| SWDA.MI | 2021-12-28–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.40% | 29.96% | -9.21% | 49.25% | 109 |
| SWDA.MI | 2021-12-28–2026-12-23 | Uscita totale al primo rosso | 7.92% | 46.25% | -7.96% | 50.87% | 98 |
| SWDA.MI | 2021-12-28–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 4.81% | 26.40% | -8.20% | 43.11% | 88 |
| VCEU.MI | 2024-05-14–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 8.26% | 23.02% | -7.56% | 49.28% | 45 |
| VCEU.MI | 2024-05-14–2026-12-23 | Uscita totale al primo rosso | 9.38% | 26.36% | -7.56% | 50.30% | 46 |
| VCEU.MI | 2024-05-14–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.91% | 16.15% | -7.56% | 46.10% | 44 |
| WS5X.MI | 2025-07-14–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 5.01% | 7.31% | -6.25% | 45.52% | 26 |
| WS5X.MI | 2025-07-14–2026-12-23 | Uscita totale al primo rosso | 4.48% | 6.53% | -7.22% | 45.18% | 23 |
| WS5X.MI | 2025-07-14–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 3.33% | 4.83% | -6.85% | 40.22% | 23 |
| WSPX.MI | 2025-07-11–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 2.07% | 3.02% | -7.68% | 43.00% | 29 |
| WSPX.MI | 2025-07-11–2026-12-23 | Uscita totale al primo rosso | -0.07% | -0.11% | -8.91% | 40.49% | 29 |
| WSPX.MI | 2025-07-11–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | -2.74% | -3.95% | -9.02% | 33.76% | 26 |
| XAIX.MI | 2025-04-15–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.59% | 11.38% | -15.47% | 49.53% | 37 |
| XAIX.MI | 2025-04-15–2026-12-23 | Uscita totale al primo rosso | 6.18% | 10.66% | -17.32% | 50.06% | 34 |
| XAIX.MI | 2025-04-15–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 2.33% | 3.97% | -12.56% | 38.41% | 32 |
| XDEM.MI | 2024-01-30–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.44% | 19.83% | -14.05% | 44.65% | 56 |
| XDEM.MI | 2024-01-30–2026-12-23 | Uscita totale al primo rosso | 6.49% | 19.98% | -13.40% | 45.91% | 49 |
| XDEM.MI | 2024-01-30–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 7.69% | 23.93% | -9.19% | 40.45% | 46 |
| XDEV.MI | 2023-10-16–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 12.05% | 43.71% | -8.04% | 49.60% | 59 |
| XDEV.MI | 2023-10-16–2026-12-23 | Uscita totale al primo rosso | 11.49% | 41.42% | -9.58% | 52.02% | 60 |
| XDEV.MI | 2023-10-16–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 10.72% | 38.34% | -5.59% | 46.77% | 55 |
| XDWH.MI | 2023-10-02–2026-12-23 | 25% al primo rosso + 25% dopo 3 sedute + residuo su pendenza/accelerazione | 6.91% | 24.04% | -8.82% | 48.35% | 72 |
| XDWH.MI | 2023-10-02–2026-12-23 | Uscita totale al primo rosso | 3.11% | 10.38% | -12.94% | 47.24% | 65 |
| XDWH.MI | 2023-10-02–2026-12-23 | 50% al primo rosso + 50% dopo 3 sedute rosse | 5.34% | 18.25% | -7.33% | 39.03% | 69 |

## Protocollo prospettico

Le tre regole restano congelate. Si registrano segnali, prezzi di esecuzione, posizione residua e P&L di ciascuna regola in modalità shadow. Nessuna regola viene promossa sulla base di questo holdout esplorativo.
