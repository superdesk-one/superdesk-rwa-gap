# Superdesk RWA Gap

A free, open-source TradingView indicator (Pine Script v6). It finds the perps and tokens of the asset on your chart on crypto exchanges, and shows how far each of them is from the real price.

**[Open it on TradingView](https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/)** · [Русский](README.ru.md)

![The indicator on NVDA](img/chart-nvda.jpg)

## What you see

- **Zero** is the real price. +1 means a market is 1% more expensive.
- **Grey band:** from the lowest gap to the highest one. **Green line:** the middle gap. **Red line:** the market on your chart.
- **Grey background:** the real market is closed, so the gap is measured against its last price.
- **Table:** price, gap now, typical gap and the number of bars counted. The market that usually stays closest comes first.

## Why use it instead of two charts

- Up to 16 markets by the ticker you have open: `NVDAUSDC.P`, `NVDAXUSD` and `NVDA` all lead to the same share.
- The real price includes pre-market and after-hours.
- USDT prices are converted to dollars. Without this, a small USDT discount looks like a cheap share.
- A price counts only if it comes from the current bar. An old price is never compared with a new one.
- The typical gap uses closed bars from open hours only.
- Works for US shares and ETFs, gold, silver, oil, other metals, indices, some currencies, and companies before an IPO.

| | Markets |
|---|---|
| Perps | trade.xyz (Hyperliquid), Lighter, Binance, OKX, Bybit, Bitget, Gate, Coinbase, Backpack, Kraken |
| Tokens | xStocks (Kraken, Bybit, Hyperliquid), Ondo (Gate, MEXC), bStocks (Binance) |
| Gold tokens | XAUT (Bybit, OKX), PAXG (Binance, Kraken) |

No asset trades on every market. The table lists only the ones that were found.

## Install

Open the [TradingView page](https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/) and press "Use on chart". Or paste [`superdesk-rwa-gap.pine`](superdesk-rwa-gap.pine) into the Pine Editor. Use a chart of 30 minutes or lower.

Two alerts are included: a gap wider than your limit at any time, and the same only while the real market is open.

## Can you trade the gap?

We tested the obvious trade: when two perps of the same asset are more than 0.4% apart, buy the cheap one, short the dear one, close when they meet. 19 US shares and gold, 5 exchanges, 15-minute candles, 52 days (November 8 to December 30, 2026), $5,000 a side, no leverage, after fees, spread and funding.

| Filled at | Won | Result |
|---|---|---|
| the price on the screen when the gap appeared | 136 of 142 (96%) | +$1,821 |
| the next candle | 39 of 142 (27%) | -$750 |

So no, not by hand. What else we found:

- **A case that worked.** November 27, the closing bell in New York: Micron at $654.01 on trade.xyz and $647.19 on Bitget. Filled on the next candle, closed 15 minutes later: +$43. Only 2 of 142 gaps were above 1%, both in that same minute.

![Micron perp on two exchanges at the closing bell](img/mu.jpg)

- **Funding is the bigger number.** A $10,000 long in the NVDA perp paid $139 on trade.xyz and $114 on Binance over the window. A token has no funding, but has an issuer and thinner trading.
- **Own the share, short the perp:** 17 of 19 names above zero on trade.xyz, 2.3% a year in the middle, on the full capital. Below the 4% we asked for before the test.
- **Where to click:** the dearest and the cheapest perp are usually 0.08% apart, and around 0.25% one percent of the time.

Every signal is in [`study/signals.csv`](study/signals.csv).

### Where these numbers can be wrong

- A candle close is the last trade. On two exchanges it can be minutes apart, so some gaps never existed at one moment.
- We tested two market orders by a person. Faster traders with maker orders will get another result.
- The 142 trades came at 52 different moments. 52 days is a short window.
- Taker fees used, per fill: trade.xyz 0.009% (shares, growth mode) and 0.09% (gold), Binance 0.05%, Bybit 0.055%, Bitget 0.06%, Gate 0.075%, plus 0.02% for the spread. Your tier may differ. Funding is counted for trade.xyz and Binance only.
- The first run used a higher trade.xyz fee and a lower Gate fee. The trade failed there too.

### Run it yourself

Python 3.11 or newer, no packages needed.

```bash
cd study
python3 fetch.py data                  # the last 52 days, public endpoints, about 2 minutes
python3 pairs.py data signals.csv      # the trade
python3 funding.py data                # the funding
```

`fetch.py` always takes the latest 52 days, so your numbers will move.

## Limits of the indicator

- Above 30 minutes it shows a message in place of the table: bars of different markets close at different times.
- Korean shares are converted from won with a daily rate, so half a percent there can be only the rate.
- Index perps often follow futures, while the reference here is the cash index.

## License

[MPL 2.0](LICENSE), the same as on TradingView. Made by [Superdesk](https://superdesk.one). Not financial advice.
