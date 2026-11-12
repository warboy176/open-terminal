import asyncio
import time
from typing import Dict, List, Tuple
from yfinance import Ticker
import ccxt.async_support as ccxt
import feedparser
from config import STOCKS, CRYPTOS, HEADLINES

# Rate limiting configuration to avoid hitting API limits
RATE_LIMIT_DELAY = 0.1  # seconds between requests to avoid throttling

async def fetch_stock_data(stocks: List[str]) -> Dict[str, Dict]:
    """
    Fetches live stock data for a list of symbols using yfinance.
    Uses rate limiting to prevent API abuse.
    """
    results = {}
    for symbol in stocks:
        try:
            ticker = Ticker(symbol)
            info = ticker.info
            # Only fetch relevant fields to reduce overhead
            data = {
                "symbol": symbol,
                "price": info.get("currentPrice", 0),
                "change": info.get("regularMarketChange", 0),
                "change_percent": info.get("regularMarketChangePercent", 0),
                "volume": info.get("volume", 0),
                "open": info.get("open", 0),
                "high": info.get("dayHigh", 0),
                "low": info.get("dayLow", 0),
                "previous_close": info.get("previousClose", 0)
            }
            results[symbol] = data
            await asyncio.sleep(RATE_LIMIT_DELAY)  # Rate limiting
        except Exception as e:
            print(f"Error fetching stock data for {symbol}: {e}")
            results[symbol] = {"error": str(e)}
    return results

async def fetch_crypto_data(cryptos: List[str]) -> Dict[str, Dict]:
    """
    Fetches live cryptocurrency data using CCXT.
    Uses rate limiting to prevent API abuse.
    """
    results = {}
    exchange = ccxt.binance()  # Using Binance as an example free exchange
    try:
        markets = await exchange.load_markets()
        for symbol in cryptos:
            try:
                market = exchange.market(symbol)
                ticker = await exchange.fetch_ticker(symbol)
                data = {
                    "symbol": symbol,
                    "price": ticker.get("last", 0),
                    "change": ticker.get("change") or 0,
                    "change_percent": ticker.get("percentage") or 0,
                    "high": ticker.get("high", 0),
                    "low": ticker.get("low", 0),
                    "volume": ticker.get("baseVolume", 0)
                }
                results[symbol] = data
                await asyncio.sleep(RATE_LIMIT_DELAY)  # Rate limiting
            except Exception as e:
                print(f"Error fetching crypto data for {symbol}: {e}")
                results[symbol] = {"error": str(e)}
    except Exception as e:
        print(f"Error initializing exchange: {e}")
        for symbol in cryptos:
            results[symbol] = {"error": str(e)}
    finally:
        await exchange.close()
    return results

async def fetch_headlines(feed_urls: List[str]) -> List[Dict]:
    """
    Fetches latest headlines from RSS feeds.
    Uses rate limiting to prevent API abuse.
    """
    headlines = []
    for url in feed_urls:
        try:
            parsed = feedparser.parse(url)
            for entry in parsed.entries[:5]:  # Limit to top 5 per feed
                headline = {
                    "title": entry.title,
                    "link": entry.link,
                    "published": entry.published,
                    "source": parsed.feed.get("title", "Unknown")
                }
                headlines.append(headline)
            await asyncio.sleep(RATE_LIMIT_DELAY)  # Rate limiting
        except Exception as e:
            print(f"Error fetching headlines from {url}: {e}")
    return headlines

# Exported functions for use in other modules
fetch_stock_data = fetch_stock_data
fetch_crypto_data = fetch_crypto_data
fetch_headlines = fetch_headlines
