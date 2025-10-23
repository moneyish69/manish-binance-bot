
import time
import math
from utils import logger, validate_symbol, validate_quantity

def twap_execute(place_order_func, symbol: str, side: str, total_qty: float, slices: int, interval_sec: int):
    if not (validate_symbol(symbol) and validate_quantity(total_qty)):
        raise ValueError("Validation failed")
    if slices <= 0 or interval_sec < 0:
        raise ValueError("Invalid slices/interval")
    qty_per_slice = total_qty / slices
    logger.info(f"Starting TWAP: {total_qty} {symbol} into {slices} slices every {interval_sec}s -> {qty_per_slice} per slice")
    results = []
    for i in range(slices):
        logger.info(f"TWAP slice {i+1}/{slices}")
        res = place_order_func(symbol, side, qty_per_slice)
        results.append(res)
        if i < slices-1:
            time.sleep(interval_sec)
    logger.info("TWAP complete")
    return results
