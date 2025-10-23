
import time
from utils import logger, validate_symbol, validate_quantity

def build_grid(symbol: str, side: str, lower_price: float, upper_price: float, steps: int, qty_per_order: float, place_limit):
    if not validate_symbol(symbol) or not validate_quantity(qty_per_order):
        raise ValueError("Validation failed")
    if lower_price >= upper_price or steps <= 0:
        raise ValueError("Invalid grid params")
    step_size = (upper_price - lower_price) / steps
    grid_orders = []
    logger.info(f"Building grid for {symbol}: {steps} steps from {lower_price} to {upper_price}")
    for i in range(steps+1):
        price = lower_price + i * step_size
        logger.info(f"Placing grid limit order at {price}")
        o = place_limit(symbol, 'BUY' if side=='BUY' else 'SELL', qty_per_order, price)
        grid_orders.append(o)
        time.sleep(0.1)
    logger.info('Grid placement complete')
    return grid_orders
