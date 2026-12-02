# Cointegration

## Correlation vs cointegration
- Correlation: short-term co-movement. Says nothing about long-run distance.
- Cointegration: each series is non-stationary, but y − β·x is stationary.
  The spread is bounded, like a dog on a leash.
- Independent random walks can show high level-correlation and a good-looking
  regression (spurious regression). Experiment: median |corr| = 0.39.

## Engle-Granger
1. OLS y = α + β·x + ε; β is the hedge ratio, ε is the spread.
2. Test ε for stationarity.
Critical values differ from a plain ADF because β was fitted to make ε look
stationary. Use statsmodels coint (MacKinnon values).
Experiment on 300 unrelated pairs: false positive rate EG = 4%, naive ADF = 13%.

## Notes for the project
- Use log prices.
- Result can depend on which asset is y; test both directions.
- Cointegration found in-sample can disappear. Out-of-sample checks come later.

## Uniswap V3 (overview)
Concentrated liquidity; depth varies with price; use the Quoter for quotes;
fee tiers matter; sqrtPriceX96 needs a decimals adjustment.

## Time-varying hedge ratios
A single β from the full history goes stale. Rolling OLS re-fits β on the last
`window` points. Simulation (true β drifting 1.0 → 1.4, true half-life 6.6):
static β gave half-life 1,274; window 24 gave 3.4 (absorbs the signal, fake
edge); window 168 gave 7.1 (closest); window 1440 gave 21.1 (stale).
Rules: don't run EG p-values on a rolling-β spread (it flatters stationarity);
in a backtest, β at time t must use data only up to t−1.
Kalman filter is optional, only if rolling OLS fails.

## Pair universe
Criteria: real fundamental link, equilibrium std above the cost floor
(~0.3% at 0.05% pool fees), cheap deep pools.
- Stable pegs and wrapped assets: strong link but spreads are likely below the
  cost floor.
- LST: strong link but wstETH/rETH/cbETH drift upward vs ETH (staking rewards).
- Majors and sector pairs: wider spreads, weaker links, thinner pools.
Data: CoinGecko Demo API, hourly via market_chart/range, 365-day limit.

## Multiple testing
Testing m pairs at 5% yields about 0.05·m false positives. Bonferroni (p < α/m)
is safe but misses real pairs. Benjamini-Hochberg controls the false discovery
rate: sort p-values, find the largest rank i with p_(i) ≤ (i/m)·α, select all up
to it. Used for screening in Phase 4.
Out-of-sample: pick β on a training window, test the spread on later data with a
standard ADF (valid because nothing was fitted on it). Use each OOS window once.
Experiment (10 true / 90 null pairs): <fill in the three rows>.