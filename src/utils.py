
import os
import logging
from dotenv import load_dotenv
from datetime import datetime
from typing import Optional

load_dotenv()

# Logging setup
LOG_FILE = os.getenv("BOT_LOG_FILE", "bot.log")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("binance_bot")

# Read API keys from env safely
API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")
TESTNET = os.getenv("BINANCE_TESTNET", "True").lower() in ("true", "1", "yes")

def validate_symbol(symbol: str) -> bool:
    # Basic validation: symbol pattern like BTCUSDT
    if not symbol or not symbol.isalnum():
        logger.error(f"Invalid symbol: {symbol}")
        return False
    return True

def validate_quantity(q: float) -> bool:
    try:
        q = float(q)
        if q <= 0:
            logger.error(f"Quantity must be > 0, got {q}")
            return False
        return True
    except Exception as e:
        logger.error(f"Invalid quantity: {q} -> {e}")
        return False

def validate_price(p: Optional[float]) -> bool:
    if p is None:
        return True
    try:
        p = float(p)
        if p <= 0:
            logger.error(f"Price must be > 0, got {p}")
            return False
        return True
    except Exception as e:
        logger.error(f"Invalid price: {p} -> {e}")
        return False
