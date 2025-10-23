
# manish-binance-bot

CLI-based Binance USDT-M Futures bot (simulation-first). This package provides:
- Market and Limit order CLIs (`src/market_orders.py`, `src/limit_orders.py`)
- Advanced strategies examples in `src/advanced/` (OCO, TWAP, Grid)
- Structured logging to `bot.log`
- No API keys included. Use `.env` to provide your own keys.

## Setup

1. Clone or unzip the project.
2. Create and activate a Python environment (Python 3.8+ recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # mac/linux
   venv\Scripts\activate       # windows
   ```
3. Install dependencies:
   ```bash
   pip install python-dotenv
   ```
   *Optional (for live trading)*:
   ```bash
   pip install binance-connector
   ```
4. Copy `.env.example` -> `.env` and add your keys:
   ```
   BINANCE_API_KEY=your_api_key_here
   BINANCE_SECRET_KEY=your_secret_here
   BINANCE_TESTNET=True
   BOT_LOG_FILE=bot.log
   ```
   **Important:** Do NOT commit your `.env` with real keys to public repos.

## Usage (simulation mode if no keys provided)

Place a market order (simulated):
```bash
python src/market_orders.py BTCUSDT BUY 0.001
```

Place a limit order (simulated):
```bash
python src/limit_orders.py BTCUSDT SELL 0.001 40000
```

TWAP example (use programmatic call):
```py
from src.advanced.twap import twap_execute
from src.market_orders import place_market_order
twap_execute(place_market_order, "BTCUSDT", "BUY", total_qty=0.01, slices=5, interval_sec=10)
```

OCO example:
```py
from src.advanced.oco import place_oco
place_oco("BTCUSDT", "BUY", 0.01, take_profit_price=42000, stop_price=39000, stop_limit_price=38900)
```

## What's included
- `src/market_orders.py`, `src/limit_orders.py`
- `src/advanced/oco.py`, `twap.py`, `grid_strategy.py`
- `src/utils.py` (validation + logging)
- `.env.example` (do not put secrets here in repo)
- `bot.log` (generated at runtime)
- `report.pdf` (short summary)
- `README.md` (this file)

## Notes
- This starter focuses on correctness of validations, clear logging, and extendability.
- To move to live trading: replace `SimulatedClient` with official Binance Futures client
  and ensure you use testnet endpoints first.
