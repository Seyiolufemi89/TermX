from abc import ABC, abstractmethod
from termx.core.schemas import Quote, HistoryPoint, NewsItem

class MarketDataProvider(ABC):
    @abstractmethod
    def get_quote(self, symbol: str) -> Quote:
        pass

    @abstractmethod
    def get_history(self, symbol: str, period: str = "1mo") -> list[HistoryPoint]:
        pass

    @abstractmethod
    def get_news(self, symbol: str, limit: int = 10) -> list[NewsItem]:
        pass

