import argparse
from test_order import place_order

from logging_config import logging_config
import logging

logging_config()

parser = argparse.ArgumentParser()

parser.add_argument('--symbol', type=str , help= "Symbol", required=True)
parser.add_argument('--side', type=str , help= "Side", required=True)
parser.add_argument('--type', type=str , help= "Type", required=True)
parser.add_argument('--quantity', type=float , help= "Quantity", required=True)
parser.add_argument('--price', type=float , help= "Price")

args = parser.parse_args()


try:

    



    print("Order Summary:")
    print(f"symbol : {args.symbol}")
    print(f"side : {args.side}")
    print(f"type : {args.type}")
    print(f"quantity : {args.quantity}")
    if args.type.upper() == "LIMIT":
        print(f"price : {args.price}")

    logging.info(f"Order Request: {args}")

    if args.side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if args.type.upper() not in ["MARKET", "LIMIT"]:
        raise ValueError("Type must be MARKET or LIMIT")

    if args.quantity <= 0:
        raise ValueError("Quantity must be positive")

    response = place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

    logging.info(f"Order Response: {response}")

    print("\n Order Placed : ")
    print(f"Order ID: {response.get('orderId')}")
    print(f"Status: {response.get('status')}")
    print(f"Executed Qty: {response.get('executedQty')}")
    print(f"Avg Price: {response.get('avgPrice')}")
    




except Exception as e:
    logging.error(str(e))
    print("Error:", str(e))




