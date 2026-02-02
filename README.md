# Binance Futures Testnet Trading Bot

A Python CLI-based trading bot for placing orders on the Binance Futures Testnet (USDT-M). This project demonstrates clean architecture, production-grade logging, and error handling.

## Features

- **Order Types**: MARKET, LIMIT, STOP, TAKE_PROFIT.
- **Sides**: BUY, SELL.
- **Safety**: Input validation, Error handling, Logging (file + console).
- **Architecture**: Modular design (Client, Orders, Validators, CLI).
- **Bonus**: Stop-Limit order support and Interactive Confirmation (use `--yes` to skip).

## Prerequisites

- Python 3.8+
- [Binance Futures Testnet Account](https://testnet.binancefuture.com/en/futures/BTCUSDT)

## Setup

1. **Clone the repository** (if applicable) or navigate to the project folder.

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Create a `.env` file in the `trading_bot` directory (where `requirements.txt` is) with your API credentials:
   ```env
   BINANCE_TESTNET_API_KEY=your_api_key_here
   BINANCE_TESTNET_API_SECRET=your_api_secret_here
   ```
   
   **How to get Testnet Keys:**
   1. Log in to [Binance Futures Testnet](https://testnet.binancefuture.com/en/futures/BTCUSDT).
   2. In the bottom panel, look for "API Key". If you don't see it, go to your account dashboard or register a new testnet account.
   3. Copy the Key and Secret.

## Usage

Run the bot using the module syntax from the root directory (`d:/Trading bot/trading_bot`):

```bash
# General Syntax
python -m bot.cli [SYMBOL] [SIDE] [TYPE] [QUANTITY] [OPTIONS]
```

### Examples

**1. Place a MARKET BUY Order**
Buy 0.01 BTC at market price.
```bash
python -m bot.cli BTCUSDT BUY MARKET 0.01
```

**2. Place a LIMIT SELL Order**
Sell 0.01 BTC at $50,000.
```bash
python -m bot.cli BTCUSDT SELL LIMIT 0.01 --price 50000
```

**3. Place a STOP LOSS Order (Bonus)**
Sell 0.01 BTC if price drops to $40,000 (Stop Price), triggering a limit order at $39,900.
```bash
python -m bot.cli BTCUSDT SELL STOP 0.01 --price 39900 --stop-price 40000
```

**4. Skip Confirmation**
Add `--yes` or `-y` to skip the interactive prompt.
```bash
python -m bot.cli BTCUSDT BUY MARKET 0.01 -y
```

## detailed Logging

Logs are saved to `logs/trading_bot.log`.
- Console output: INFO level (summaries and results).
- File output: DEBUG level (full request/response details).

## Assumptions & Limitations

- **Testnet Only**: Hardcoded to `https://testnet.binancefuture.com`.
- **USDT-M**: Designed for USDT-Margined futures.
- **TimeInForce**: Defaults to `GTC` (Good Till Cancel) for Limit orders.
- **Currency**: Assumes USDT as quote currency implies USDT-M params.

## Structure

```
trading_bot/
├── bot/
│   ├── client.py          # API Wrapper
│   ├── orders.py          # High-level logic & prompts
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Log setup
│   └── cli.py             # Entry point
├── logs/                  # Log files
├── README.md
├── requirements.txt
└── .env                   # Credentials (not committed)
```
