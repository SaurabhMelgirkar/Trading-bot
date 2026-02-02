import requests
import time
import hmac
import hashlib
import logging
from urllib.parse import urlencode

logger = logging.getLogger("trading_bot")

class BinanceFuturesClient:
    """
    A simple client for Binance Futures Testnet (USDT-M).
    """
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key: str, api_secret: str, base_url: str = None):
        if not api_key or not api_secret:
            raise ValueError("API Key and Secret are required.")
        
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url or self.BASE_URL
        
        # Verify connectivity
        self._check_connectivity()

    def _check_connectivity(self):
        try:
            response = requests.get(f"{self.base_url}/fapi/v1/ping")
            response.raise_for_status()
            logger.info(f"Connected to Binance Futures Testnet at {self.base_url}")
        except Exception as e:
            logger.error(f"Failed to connect to Binance Futures Testnet: {e}")
            raise 

    def _generate_signature(self, params: dict) -> str:
        """
        Generates HMAC SHA256 signature.
        """
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _request(self, method: str, endpoint: str, params: dict = None, signed: bool = False):
        """
        Internal request wrapper.
        """
        url = f"{self.base_url}{endpoint}"
        params = params or {}

        if signed:
            params['timestamp'] = int(time.time() * 1000)
            params['signature'] = self._generate_signature(params)

        headers = {
            'X-MBX-APIKEY': self.api_key
        }

        logger.debug(f"Request: {method} {url} | Params: {params}")

        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers, params=params)
            elif method.upper() == "POST":
                # For POST, Binance typically accepts params in the query string or body.
                # python-binance sends them as data/params.
                # Let's send as params in query for simplicity as per docs, or data if needed.
                # Actually, for V1 API, generally query params work for signed endpoints or form data.
                # Let's try sending as query params in URL logic or data.
                # standard approach:
                response = requests.post(url, headers=headers, params=params)
            elif method.upper() == "DELETE":
                response = requests.delete(url, headers=headers, params=params)
            else:
                raise ValueError(f"Unsupported method: {method}")

            # Log raw response mostly for debugging, careful with length
            logger.debug(f"Response Status: {response.status_code} | Body: {response.text}")

            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP Error: {e.response.text}")
            raise Exception(f"Binance API Error: {e.response.text}")
        except Exception as e:
            logger.error(f"Request Failed: {e}")
            raise

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None, time_in_force: str = "GTC"):
        """
        Places a new order.
        """
        endpoint = "/fapi/v1/order"
        
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
        }

        if price:
            params['price'] = price
        
        if stop_price:
            params['stopPrice'] = stop_price

        if order_type == 'LIMIT':
            if not price:
                raise ValueError("Price is required for LIMIT orders.")
            params['timeInForce'] = time_in_force
        
        # Stop-Limit logic validation roughly
        if order_type in ['STOP', 'TAKE_PROFIT']:
            if not price:
                 raise ValueError(f"Price is required for {order_type} orders.")
            if not stop_price:
                 raise ValueError(f"Stop Price is required for {order_type} orders.")
        
        if order_type in ['STOP_MARKET', 'TAKE_PROFIT_MARKET']:
            if not stop_price:
                 raise ValueError(f"Stop Price is required for {order_type} orders.")

        return self._request("POST", endpoint, params, signed=True)

    def get_account_info(self):
        """
        Get current account information.
        """
        endpoint = "/fapi/v2/account"
        return self._request("GET", endpoint, signed=True)
