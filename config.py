STOCKS = ["SPY", "QQQ", "AAPL", "MSFT", "NVDA", "GOOGL", "AMZN", "META", "TSLA", "AMD", "NFLX", "JPM"]
CRYPTOS = ["BTC/USDT", "ETH/USDT", "SOL/USDT", "BNB/USDT", "XRP/USDT", "ADA/USDT", "DOGE/USDT", "AVAX/USDT", "LINK/USDT", "DOT/USDT", "LTC/USDT", "TRX/USDT"]
HEADLINES = [
    # Verified live 2026-11-12. CNN business, Reuters and Yahoo Finance RSS all return nothing now
    # (Reuters retired its feeds years ago), so they are gone rather than silently empty.
    "https://feeds.bbci.co.uk/news/business/rss.xml",
    "https://www.cnbc.com/id/20910258/device/rss/rss.html",
    "https://feeds.content.dowjones.io/public/rss/mw_topstories",
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
]

# seconds between refreshes; free endpoints rate-limit, so do not go much below 15
REFRESH_SECONDS = 30
