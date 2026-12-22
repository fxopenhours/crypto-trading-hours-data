# Crypto Trading Hours Data

Spot crypto trades **24/7**. Depth does not. This dataset separates the always-open spot clock from the weekday liquidity windows that usually matter for BTC and ETH.

Live check: [is crypto market open?](https://fxopenhours.com/is-crypto-market-open)

## Direct answers

| Question | Answer |
| :--- | :--- |
| What are crypto trading hours? | Spot markets are open 24 hours a day, 7 days a week |
| Is crypto open on weekends? | Yes. Books are often thinner than on weekdays |
| Best liquidity window | Typically 13:00–21:00 UTC on weekdays |
| Are CME Bitcoin futures 24/7? | No. CME crypto futures follow Globex hours and a holiday calendar |

## Liquidity windows (UTC)

| UTC window | Typical depth | Notes |
| :--- | :--- | :--- |
| 00:00–07:00 | Lower | Asia overnight |
| 07:00–13:00 | Building | Europe opens |
| 13:00–21:00 | Highest | US hours and London overlap |
| Weekend | Uneven | Open, with more gap risk |

Forex comparison: [crypto vs forex hours](https://fxopenhours.com/guides/crypto-vs-forex-hours).

## Files

- [`crypto-hours.json`](crypto-hours.json)
- [`examples/crypto_liquidity_window.py`](examples/crypto_liquidity_window.py)

## Citation

```text
FxOpenHours. Crypto Trading Hours Data (2026).
https://github.com/fxopenhours/crypto-trading-hours-data
Live reference: https://fxopenhours.com/crypto-trading-hours
```

## Disclaimer

Educational reference only. Venue maintenance, listings, and futures hours change. Confirm the exchange status page before trading.

## License

MIT. See [LICENSE](LICENSE).
