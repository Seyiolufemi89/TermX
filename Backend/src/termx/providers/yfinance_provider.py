import yfinance as yf 
from .base import MarketDataProvider
import pandas as pd



class YFinanceProvider(MarketDataProvider):

    dat = yf.Ticker("AAPL")
    dat.history(period='1mo')

    def get_quote(self, symbol):
        
        return dat.fast_info


    def get_history(self, symbol, period):
        return dat.history(period=period)

    def get_news(self, symbol, limit):
        return dat.news