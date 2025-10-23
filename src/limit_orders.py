
import argparse
import time
from utils import logger, validate_symbol, validate_quantity, validate_price, API_KEY, SECRET_KEY

class SimulatedClient:
    def __init__(self):
        self.orders = []

    def new_order(self, symbol, side, type, quantity, price=None, timeInForce="GTC", params=None):
        order = {
            "symbol": symbol,
            "side": side,
            "type": type,
            "quantity": quantity,
            "price": price,
            "timeInForce": timeInForce,
            "status": "NEW",
            "orderId": int(time.time()*1000)
        }
        self.orders.append(order)
        return order

client = SimulatedClient()

def place_limit_order(symbol: str, side: str, quantity: float, price: float, tif="GTC"):
    if not (validate_symbol(symbol) and validate_quantity(quantity) and validate_price(price)):
        raise ValueError("Validation failed")
    logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price} TIF={tif}")
    if API_KEY is None or SECRET_KEY is None:
        logger.warning("API keys not found. Running in SIMULATION mode.")
    order = client.new_order(symbol=symbol, side=side, type="LIMIT", quantity=quantity, price=price, timeInForce=tif)
    logger.info(f"Order response: {order}")
    return order

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Place a LIMIT order (simulated)')
    parser.add_argument('symbol', type=str, help='Trading symbol e.g., BTCUSDT')
    parser.add_argument('side', type=str, choices=['BUY','SELL'], help='BUY or SELL')
    parser.add_argument('quantity', type=float, help='Quantity')
    parser.add_argument('price', type=float, help='Limit price')
    parser.add_argument('--tif', type=str, default='GTC', help='Time in force (default GTC)')
    args = parser.parse_args()
    resp = place_limit_order(args.symbol.upper(), args.side.upper(), args.quantity, args.price, tif=args.tif)
    print(resp)
