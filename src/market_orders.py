
import argparse
import time
from utils import logger, validate_symbol, validate_quantity, API_KEY, SECRET_KEY, TESTNET

# NOTE: This example uses a simple lightweight client simulation. For real trading, install
# 'binance-connector' or 'python-binance' and replace the simulated client with the official one.
class SimulatedClient:
    def __init__(self):
        self.orders = []

    def new_order(self, symbol, side, type, quantity, price=None, params=None):
        order = {
            "symbol": symbol,
            "side": side,
            "type": type,
            "quantity": quantity,
            "price": price,
            "status": "FILLED" if type=='MARKET' else "NEW",
            "orderId": int(time.time()*1000)
        }
        self.orders.append(order)
        return order

client = SimulatedClient()

def place_market_order(symbol: str, side: str, quantity: float):
    if not validate_symbol(symbol) or not validate_quantity(quantity):
        raise ValueError("Validation failed")
    logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
    if API_KEY is None or SECRET_KEY is None:
        logger.warning("API keys not found. Running in SIMULATION mode.")
    # Replace with real client call for live trading
    order = client.new_order(symbol=symbol, side=side, type="MARKET", quantity=quantity)
    logger.info(f"Order response: {order}")
    return order

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Place a MARKET order (simulated)')
    parser.add_argument('symbol', type=str, help='Trading symbol e.g., BTCUSDT')
    parser.add_argument('side', type=str, choices=['BUY','SELL'], help='BUY or SELL')
    parser.add_argument('quantity', type=float, help='Quantity in contract/coin units')
    args = parser.parse_args()
    try:
        resp = place_market_order(args.symbol.upper(), args.side.upper(), args.quantity)
        print(resp)
    except Exception as e:
        logger.exception("Failed to place market order")
        raise
