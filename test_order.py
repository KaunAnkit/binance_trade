from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

client = Client(api_key, api_secret, testnet=True)


def place_order(symbol, side, order_type, quantity, price=None):
    try:
        
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

       
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("LIMIT order requires price")
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        return response

    except Exception as e:
        raise Exception(f"Order Failed: {str(e)}")