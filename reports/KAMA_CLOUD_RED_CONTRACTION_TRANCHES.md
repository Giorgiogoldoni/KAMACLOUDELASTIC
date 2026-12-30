# KAMA CLOUD ELASTIC 2.0 — staged-entry comparison

Cost-free exploratory comparison. Signals are formed at close and executed at next open. All variants share identical colour rules and exits; only deployment of the first 50% differs. The second 50% is added on GREEN confirmation. If width expands, remaining red-phase tranches pause; they resume only on a later narrowing close while the cloud remains RED. GREEN confirmation supersedes any unfilled red-phase tranches and takes the position to 100%.

- single_50: all 50% on first confirmed red contraction.
- two_25 (KAMA CLOUD ELASTIC 2.0): 25% on first narrowing close, 25% on next narrowing close(s).
- three_equal: three equal tranches totalling 50%, each on a narrowing close.

## Equal-weight ETF summary (descriptive, in-sample)

    variant  etfs mean_cagr median_cagr mean_total_return mean_max_drawdown mean_exposure mean_transactions
  single_50    34     3.27%       2.93%            35.73%           -14.80%        37.64%             106.8
three_equal    34     3.27%       2.93%            35.57%           -14.80%        37.76%             107.4
     two_25    34     3.26%       2.93%            35.79%           -14.80%        37.63%             107.1

## Limits

These are descriptive full-history ETF averages, not an out-of-sample portfolio test. Different exposure and timing can change CAGR and drawdown. No transaction costs are included, as requested. A preferred variant must be confirmed on a frozen chronological holdout and prospectively.
