import yfinance as yf
import pandas as pd
from src.exception.project_exception import ProjectException
import sys

class YahooFetcher():
    def __init__(self):
        pass

    def fetch_yahoo_data(self,ticker:str,period:str='10y',interval:str='1d') -> pd.DataFrame:

        
        """
        Fetch historical OHLCV data for a single ticker from Yahoo Finance.

        Parameters
        ----------
        ticker : str
            Asset ticker (e.g., RELIANCE.NS, ^NSEI, GC=F)
        period : str
            Historical period to download (default: 10 years)
        interval : str
            Data interval (default: 1 day)

        Returns
        -------
        pd.DataFrame
            DataFrame containing OHLCV data with standardized column names
        """

        try:
            ticker_object = yf.Ticker(ticker)

            df = ticker_object.history(
                period=period,
                interval=interval
            )

            if df.empty:
                raise ValueError(f"No data returned for ticker: {ticker}")

            # Reset index to make date a column
            df.reset_index(inplace=True)

            # Standardize column names
            df = df.rename(columns={
                "Date": "date",
                "Open": "open",
                "High": "high",
                "Low": "low",
                "Close": "close",
                "Volume": "volume"
            })

            # Keep only required columns
            df = df[["date", "open", "high", "low", "close", "volume"]]

            return df
        
        except Exception as e:
            raise ProjectException(e,sys)
        
if __name__=="__main__":
    obj = YahooFetcher()
    df = obj.fetch_yahoo_data(ticker="^NSEI",period='1y')
    print(df.head())
    print(df.shape)