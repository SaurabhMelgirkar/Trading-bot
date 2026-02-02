import argparse
import sys
import os
from dotenv import load_dotenv
from .client import BinanceFuturesClient
from .orders import execute_order
from .logging_config import setup_logging

def main():
    # 1. Setup Logging
    # We assume 'logs' dir sits relative to run location or project root.
    # Let's try to locate the logs dir relative to this file or current cwd.
    # The structure is trading_bot/bot/cli.py. Logs is trading_bot/logs.
    # If filtered to cwd, we can just say "logs".
    logger = setup_logging()

    # 2. Load Env
    load_dotenv() # Looks for .env in current dir or parents
    
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        print("❌ Error: credentials not found.")
        print("Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET in a .env file or environment variables.")
        sys.exit(1)

    # 3. Argument Parsing
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    
    parser.add_argument("symbol", type=str, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("side", type=str, choices=["BUY", "SELL"], help="Order side (BUY/SELL)")
    parser.add_argument("type", type=str, choices=["MARKET", "LIMIT", "STOP", "TAKE_PROFIT"], help="Order type (MARKET/LIMIT/STOP/TAKE_PROFIT)")
    parser.add_argument("quantity", type=float, help="Order quantity")
    parser.add_argument("--price", "-p", type=float, help="Order price (Required for LIMIT/STOP)")
    parser.add_argument("--stop-price", "-sp", type=float, help="Stop price (Required for STOP/TAKE_PROFIT)")
    parser.add_argument("--yes", "-y", action="store_true", help="Skip confirmation prompt")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose logging")

    args = parser.parse_args()

    # Update logging level if verbose
    if args.verbose:
        logger.setLevel(logging.DEBUG) # Root logger debug

    try:
        # 4. Initialize Client
        client = BinanceFuturesClient(api_key, api_secret)
        
        # 5. Execute Order
        execute_order(
            client, 
            args.symbol, 
            args.side, 
            args.type, 
            args.quantity, 
            args.price, 
            args.stop_price,
            skip_confirm=args.yes
        )

    except Exception as e:
        print(f"\n❌ Application Error: {e}")
        logger.critical(f"App validation/execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
