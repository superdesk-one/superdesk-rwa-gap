<div align="center">

<a href="https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png"><img alt="Is the token cheaper than the real thing? Superdesk RWA Gap, a free TradingView indicator" src="assets/banner-light.png" width="100%"></picture></a>

# Superdesk RWA Gap

The same share, ounce of gold or barrel of oil trades as a perp or a token on more than ten crypto exchanges.<br>This indicator finds those markets and shows how far each one is from the real price.

### [▶ Add it to your chart on TradingView](https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/)

Free. The code is open. You need only a TradingView account.

![Pine Script v6](https://img.shields.io/badge/Pine_Script-v6-04724A)
![License MPL 2.0](https://img.shields.io/badge/license-MPL_2.0-04724A)
[![TradingView](https://img.shields.io/badge/TradingView-Superdesk-04724A)](https://www.tradingview.com/u/Superdesk/)

[What you see](#what-you-see) · [What it covers](#what-it-covers) · [Install](#install) · [Can you trade the gap?](#can-you-trade-the-gap) · [Limits](#limits) · [Русский](README.ru.md) · [Superdesk](https://superdesk.one/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)

<a href="https://www.saashub.com/superdesk-one?utm_source=badge&utm_campaign=badge&utm_content=superdesk-one&badge_variant=color&badge_kind=approved" target="_blank"><img src="https://cdn-b.saashub.com/img/badges/approved-color.png?v=1" alt="Superdesk.one badge" width="150" style="max-width: 150px;"/></a>
[![Measured by Faceabot](https://faceabot.com/badge/one.superdesk/superdesk-mcp.svg)](https://faceabot.com/tools/one.superdesk/superdesk-mcp)
[![contextdog status](https://contextdog.com/badge/one.superdesk/superdesk-mcp.svg)](https://contextdog.com/s/one.superdesk/superdesk-mcp)
[![Listed on SkillsLLM](https://skillsllm.com/badges/listed.svg?slug=superdesk)](https://skillsllm.com/skill/superdesk)
[![SkillsLLM Automated Security Scan](https://skillsllm.com/badges/security.svg?slug=superdesk)](https://skillsllm.com/skill/superdesk)

</div>

## What you see

![Superdesk RWA Gap on gold: 12 markets in a table and the gap of each one to the real price](assets/chart-gold.png)

- **Zero** is the real price. +1 means a market is 1% more expensive.
- **Grey band:** from the lowest gap to the highest one.
- **Green line:** the middle gap of all markets. **Red line:** the market you have open.
- **Grey background:** the real market is closed. The gap is measured against its last price.
- **Table:** price, gap now, typical gap and the number of bars counted. The market with the smallest typical gap comes first.

The same on NVIDIA, where the share sleeps at night and the perps do not:

![Superdesk RWA Gap on NVIDIA: perps and tokens against the share](assets/chart-nvda.png)

## What it covers

| | |
|---|---|
| **Perps** | trade.xyz (Hyperliquid), Lighter, Binance, OKX, Bybit, Bitget, Gate, Coinbase, Backpack, Kraken |
| **Tokens** | xStocks (Kraken, Bybit, Hyperliquid), Ondo (Gate, MEXC), bStocks (Binance), XAUT (Bybit, OKX), PAXG (Binance, Kraken) |
| **Assets** | US shares and ETFs, gold, silver, platinum, palladium, copper, oil, natural gas, S&P 500, Nasdaq 100, Nikkei 225, Samsung, SK Hynix, EUR, GBP, JPY |
| **Before an IPO** | works if at least 2 markets trade the company. The middle price takes the place of the real one |

No asset trades on every market. The table lists only the ones that were found.

## Install

**From TradingView, 1 click.** Open [the script page](https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/), press "Use on chart".

**From the code.**
1. Copy the text of [`superdesk-rwa-gap.pine`](superdesk-rwa-gap.pine).
2. On TradingView open a chart, then the Pine Editor.
3. Paste the text into a new script and press "Add to chart".

Use a chart of 30 minutes or lower. A perp or a token shows nights and weekends; the share shows only its own hours.

## Settings

| Setting | Default | What it does |
|---|---|---|
| Compare with | Auto | Finds the real price by the ticker. You can choose a symbol or the middle of the markets |
| Pre-market and after-hours | On | Uses share prices outside the main session |
| Perps, Tokens | On | Turns each group on or off |
| Convert USDT prices to dollars | On | A small USDT discount no longer looks like a discount on the asset |
| Draw a line for every market | Off | One line per market in place of the band alone |
| Bars in the typical gap | 300 | Only bars when the real price and the market both traded |
| Ignore gaps wider than | 25% | A wider gap is usually another asset with the same ticker |
| Alert | 1% | 2 alerts: at any time, or only while the real market is open |

## How it works

1. It removes the quote currency and the token ending from the ticker, so NVDAUSDC.P, NVDAXUSD and NVDA lead to the same share.
2. It takes the real price from the exchange that lists the share. Metals, oil, indices and currencies have their own reference symbols.
3. A price counts only if it comes from the current bar. An old price is never compared with a new one.
4. USDT prices are converted to dollars. Without this step a small USDT discount looks like a cheap share.
5. The typical gap uses closed bars from open hours only, so nights and weekends do not distort it.

## Can you trade the gap?

We tested the obvious trade: when two perps of the same asset are more than 0.4% apart, buy the cheap one, short the dear one, close when they meet. 19 US shares and gold, 5 exchanges, 15-minute candles, 52 days (November 8 to December 30, 2026), $5,000 a side, no leverage, after fees, spread and funding.

| Filled at | Won | Result |
|---|---|---|
| the price on the screen when the gap appeared | 136 of 142 (96%) | +$1,821 |
| the next candle | 39 of 142 (27%) | −$750 |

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

## Limits

- Above 30 minutes the script shows a message in place of the table: bars of different markets close at different times.
- Korean shares are converted from won with a daily rate, so half a percent there can be only the rate.
- Index perps often follow futures, while the reference here is the cash index. Copper and natural gas use the front futures contract, and near a contract change the gap can stay wide for days.
- Before an IPO markets may count a different number of shares per contract. A steady gap of several percent can come from that.
- A token can be worth slightly more than one share after dividends. A perp gives no ownership, and holders pay or receive funding.
- The last bar changes until it closes. A gap is not a trade signal.

## More from Superdesk

The indicator answers one question on one chart. [Superdesk](https://superdesk.one/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap) puts the whole market on one desk, in the browser and in 14 languages.

- **[Stocks & RWA table](https://superdesk.one/tokenized-stocks/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)**: every token and perpetual of a company next to the price of the real share. More than 370 companies, funds and commodities.
- **[22 radars](https://superdesk.one/radar/screener/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)** for coins, 5 of them also for stocks, ETFs and commodities: volume spikes, liquidations, open interest, token unlocks.
- **Terminal, in development.** One window to trade on several exchanges, CEX and DEX. [Create an account](https://superdesk.one/join?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap): Pro is $0 during the beta, no card.
- **For AI agents:** [free skills for Claude](https://github.com/superdesk-one/superdesk-skills) and an [MCP server](https://github.com/superdesk-one/superdesk#for-ai-agents), read-only.

### 🤖 We build trading bots too

The first of them are already on the page, day by day, with the good days and the bad ones. A marketplace of bots opens there later.

**[Look at the bots →](https://superdesk.one/bots/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)**

### The other indicator

**[Funding Cost](https://github.com/superdesk-one/superdesk-funding-cost):** what it costs to hold a perp, in dollars, for 7 and 30 days.

## License and notes

The Pine code is under the [Mozilla Public License 2.0](LICENSE). You may use it and change it; keep the notice and publish your changes to these files under the same license. The name Superdesk, the logo, the astronaut and the pictures are ours: show them with a link to this page.

TradingView and the exchanges belong to their owners. We are not affiliated with them. This is a tool for reading the market, not investment advice.

Found a mistake? [Open an issue](../../issues): write the ticker, the timeframe and what you expected to see.
