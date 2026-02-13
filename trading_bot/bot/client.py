from binance.client import Client

class BinanceFuturesClient:
    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret)

        # Binance Futures Testnet URL
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

    def place_order(self, **order_params):
        return self.client.futures_create_order(**order_params)
