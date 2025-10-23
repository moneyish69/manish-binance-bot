
import time
from utils import logger, validate_symbol, validate_quantity

class SimulatedClient:
    def __init__(self):
        self.orders = []

    def new_order(self, **kwargs):
        order = dict(kwargs)
        order['orderId'] = int(time.time()*1000)
        order['status'] = 'NEW'
        self.orders.append(order)
        return order

    def cancel_order(self, orderId):
        for o in self.orders:
            if o.get('orderId')==orderId:
                o['status']='CANCELED'
                return o
        return None

client = SimulatedClient()

def place_oco(symbol: str, side: str, quantity: float, take_profit_price: float, stop_price: float, stop_limit_price: float):
    # Simple OCO simulation: place two orders and link them via metadata.
    if not (validate_symbol(symbol) and validate_quantity(quantity)):
        raise ValueError("Validation failed")
    logger.info(f"Placing OCO for {symbol}: TP@{take_profit_price} | SL(trigger){stop_price} limit@{stop_limit_price}")
    tp_order = client.new_order(symbol=symbol, side=side, type="LIMIT", quantity=quantity, price=take_profit_price)
    sl_order = client.new_order(symbol=symbol, side='SELL' if side=='BUY' else 'BUY', type="STOP_LOSS_LIMIT", quantity=quantity, price=stop_limit_price, stopPrice=stop_price)
    # store linkage
    oco_meta = {"oco": True, "linked": [tp_order['orderId'], sl_order['orderId']]}
    logger.info(f"OCO placed: {oco_meta}")
    return {"tp": tp_order, "sl": sl_order, "meta": oco_meta}
