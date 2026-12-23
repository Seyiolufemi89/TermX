from diskcache import Cache
from termx.providers.yfinance_provider import YFinanceProvider
from .schemas import Quote, HistoryPoint, NewsItem

cache = Cache()

cache.close()
with Cache(cache.directory) as reference:
    reference.set('key', 'value')