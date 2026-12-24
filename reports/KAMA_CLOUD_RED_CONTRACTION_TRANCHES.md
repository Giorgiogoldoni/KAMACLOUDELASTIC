# KAMA CLOUD ELASTIC 2.0 — staged-entry comparison

Cost-free exploratory comparison. Signals are formed at close and executed at next open. All variants share identical colour rules and exits; only deployment of the first 50% differs. The second 50% is added on GREEN confirmation. If width expands, remaining red-phase tranches pause; they resume only on a later narrowing close while the cloud remains RED. GREEN confirmation supersedes any unfilled red-phase tranches and takes the position to 100%.

- single_50: all 50% on first confirmed red contraction.
- two_25 (KAMA CLOUD ELASTIC 2.0): 25% on first narrowing close, 25% on next narrowing close(s).
- three_equal: three equal tranches totalling 50%, each on a narrowing close.

## Equal-weight ETF summary (descriptive, in-sample)

    variant  etfs mean_cagr median_cagr mean_total_return mean_max_drawdown mean_exposure mean_transactions
  single_50    34     6.28%       5.83%            83.43%           -20.04%        51.43%             162.2
three_equal    34     6.32%       5.89%            84.97%           -18.70%        51.08%             221.4
     two_25    34     6.27%       5.96%            84.37%           -19.56%        51.08%             192.9

## Limits

These are descriptive full-history ETF averages, not an out-of-sample portfolio test. Different exposure and timing can change CAGR and drawdown. No transaction costs are included, as requested. A preferred variant must be confirmed on a frozen chronological holdout and prospectively.
