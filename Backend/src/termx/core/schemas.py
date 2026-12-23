from pydantic import BaseModel, Field, Base


class Quote(BaseModel):
    symbol: str
    name: str
    price: float
    timestamp: float


class HistoryPoint(BaaseModel):
    date: 
