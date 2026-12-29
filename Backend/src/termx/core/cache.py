from diskcache import Cache
import pathlib

cache = Cache(pathlib("C:\\Users\\seyio\\TermX\\Backend\\src\termx\\core"))


class MarketCache:

   def __init__(self, cache_dir: Path | None = None):


#Making a cach wrapper for all methods so they load almost instantly which ic important to a bloomberg terminal