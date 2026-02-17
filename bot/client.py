import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise Exception("API key or secret not loaded from .env")

        self.client = Client(api_key, api_secret, testnet=True)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"


    def place_order(self, **kwargs):
        return self.client.futures_create_order(**kwargs)
