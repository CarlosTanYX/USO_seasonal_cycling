# Source Note

## Data sources

| Field                | Value                                                                                                |
| -------------------- | ---------------------------------------------------------------------------------------------------- |
| Source               | Yahoo Finance, via the `yfinance` Python library (https://pypi.org/project/yfinance/)                |
| Tickers              | USO (United States Oil Fund, LP), BIL (SPDR Bloomberg 1-3 Month T-Bill ETF)                          |
| Requested date range | 2007-01-01 to 2026-08-01                                                                             |
| Frequency            | Daily                                                                                                |
| Currency             | USD (both tickers; no currency conversion applied)                                                   |
| Price adjustment     | `auto_adjust=True` at download time — splits and dividends/distributions are reflected automatically |
| Download date        | _13/08/2026_                                                                                         |

## Important caveats

- **USO reverse split.** USO executed a 1-for-8 reverse share split effective 2020-04-28.
  Adjusted prices (via `auto_adjust=True`) already account for this.
- **USO structural drag.** USO is a futures-based commodity ETF and has historically
  been subject to roll cost (contango) drag independent of any trading signal applied
  to it — this is a property of the instrument, not of the strategy.
- **BIL as risk-free proxy.** BIL approximates short-term T-bill yields but is itself
  a traded fund with small NAV fluctuations, not absolutely risk-free rate.
- **Data quality flags.** `stale_close_runs` and `extreme_daily_moves_gt10pct` counts from
  the notebook's Section 2 should be spot-checked against known events (e.g. the April
  2020 reverse split, COVID, and any volatility) before being treated as clean.
