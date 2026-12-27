from diskcache import Cache
from .schemas import Quote, HistoryPoint, NewsItem

cache = Cache()


#Making a cach wrapper for all methods so they load almost instantly which ic important to a bloomberg terminal