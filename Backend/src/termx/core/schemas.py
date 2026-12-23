from pydantic import BaseModel, Field, Base
from datetime import datetime
from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    computed_field,
    model_validator,
)


class MarketModel(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False, str_strip_whitespace=True)

class Quote(MarketModel):
    symbol: str = Field(min_length=1)
    name: str
    price: float
    previous_close: float | None = Field(default=None, ge=0)
    timestamp: AwareDatetime
    market_cap: float | None  = Field(default=None, ge=0)
    volume: int | None = Field(default=None, ge=0)

    @computed_field
    @property
    def change(self) -> float:
        return self.price - self.previous_close

    @computed_field
    @property
    def change_percent(self) -> float:
        return self.change / self.previous_close * 100
    



class HistoryPoint(MarketModel):
    date: AwareDatetime
    open: float
    close: float
    high: float
    low: float
    volume: int | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def check_range(self):
        if self.low > self.high:
            raise ValueError("low cannot be greater than high")
        return self


class NewsItem(MarketModel):
    title: str = Field(min_length=1)
    publisher: str | None = None
    link: HttpUrl
    published_at: datetime


