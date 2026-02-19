import logging
from typing import Dict, Any
import requests
import pandas as pd
from datetime import datetime, timedelta
from config import API_KEY, API_SECRET, DATA_COLLECTOR_LOG_PATH

logging.basicConfig(
    filename=DATA_COLLECTOR_LOG_PATH,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class MarketDataCollector:
    def __init__(self):
        self.api_key = API_KEY
        self.api_secret = API_SECRET
        self.base_url = "https://api.example.com"
        self.headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.api_key}'
        }
    
    def collect_real_time_data(self, symbols: list) -> Dict[str, Any]:
        """Collects real-time market data for specified symbols."""
        try:
            response = requests.get(
                f"{self.base_url}/realtime",
                headers=self.headers,
                params={'symbols': ','.join(symbols)}
            )
            if response.status_code == 200:
                return response.json()
            else:
                logging.error(f"Failed to collect real-time data. Status code: {response.status_code}")
                return None
        except Exception as e:
            logging.error(f"Error in collecting real-time data: {str(e)}")
            raise

    def get_historical_data(self, symbol: str, period: str) -> pd.DataFrame:
        """Retrieves historical kline data for a given symbol and period."""
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(days=365)
            
            response = requests.get(
                f"{self.base_url}/historical/{symbol}",
                headers=self.headers,
                params={
                    'start': start_time.timestamp(),
                    'end': end_time.timestamp(),
                    'period': period
                }
            )
            if response.status_code == 200:
                data = response.json()
                df = pd.DataFrame(data)
                return df
            else:
                logging.error(f"Failed to get historical data for {symbol}. Status code: {response.status_code}")
                return None
        except Exception as e:
            logging.error(f"Error in getting historical data for {symbol}: {str(e)}")
            raise

    def handle_data_edge_cases(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Handles edge cases such as missing data points or unexpected formats."""
        try:
            if not data:
                logging.warning("No data returned from the API.")
                return None
            if 'error' in data:
                logging.error(f"API Error: {data['error']}")
                return None
            # Additional validation can be added here
            return data
        except Exception as e:
            logging.error(f"Data handling error: {str(e)}")
            raise

    def __del__(self):
        """Destructor to ensure proper cleanup."""
        logging.info("Market Data Collector instance destroyed.")