<img src="cover.png" alt="open-terminal" width="100%">

# open-terminal

**A market terminal in one screen. Live stocks, live crypto, live headlines. Free.**

A Bloomberg Terminal runs about $32,000 a year. Most people who want one don't need what that
money buys — they need prices that move, a watchlist that fits on one screen, and the news next
to it. That part is free to build, so here it is.

![open-terminal running](screenshot.png)

## What it does

- **Stocks** — price, daily change and the day's range for a watchlist you set
- **Crypto** — the same for crypto pairs, from a public exchange feed
- **Headlines** — business and markets news from BBC, CNBC, MarketWatch and CoinDesk, each
  tagged with its source
- **Refreshes itself** every 30 seconds; press `r` to refresh now, `q` to quit

No account. No API key. No sign-up. It runs in your terminal.

## Run it

```bash
git clone https://github.com/warboy176/open-terminal
cd open-terminal
pip install -r requirements.txt
python main.py
```

Needs Python 3.10 or newer and a terminal at least 120 columns wide.

## Make it yours

Everything you'd want to change is in `config.py`:

```python
STOCKS  = ["SPY", "QQQ", "AAPL", "MSFT", "NVDA", ...]
CRYPTOS = ["BTC/USDT", "ETH/USDT", "SOL/USDT", ...]
REFRESH_SECONDS = 30
```

Swap the symbols for your own. Stocks use Yahoo Finance tickers; crypto uses exchange pairs.

## What it is not

It's a display. It does not place trades, connect to a brokerage, hold exchange keys or run
strategies, and it never will in this version. Nothing on the screen is advice.

## The honest limits

- **Free data is not exchange-grade.** Stock prices come from Yahoo Finance through `yfinance`,
  which is unofficial and can be delayed. Fine for watching, not for timing a trade.
- **Free endpoints rate-limit.** Don't drop `REFRESH_SECONDS` much below 15, or you'll start
  seeing symbols marked *unavailable*.
- **It is a fraction of a real terminal.** No order book, no fundamentals, no analytics. If you
  need those, you need the $32,000 product. Most people don't.

## Built with

[Textual](https://github.com/Textualize/textual) for the interface,
[yfinance](https://github.com/ranaroussi/yfinance) for stocks,
[ccxt](https://github.com/ccxt/ccxt) for crypto and
[feedparser](https://github.com/kurtmckee/feedparser) for news.

---

Built by Warboy. Free, and it stays free.
