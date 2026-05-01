# Binance Futures Testnet Trading Bot

A robust, modular Python CLI application to place orders on the Binance Futures Testnet (USDT-M). 
It features input validation, structured code, rich terminal output, and comprehensive logging.

## Features
- **Order Types**: MARKET, LIMIT, STOP (Stop-Limit).
- **Sides**: BUY, SELL.
- **Validation**: Checks for valid symbols, required price parameters, and positive quantities.
- **Rich CLI UX**: Utilizes `Typer` and `Rich` for a beautifully formatted CLI experience.
- **Logging**: All API interactions, errors, and responses are logged locally to `bot.log`.

## Prerequisites
- Python 3.8+
- Binance Futures Testnet Account

## Setup Instructions

1. **Clone or Download the Repository**
   Navigate to the project folder.

2. **Install Dependencies**
   It's recommended to use a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   Rename `.env.example` to `.env` and add your Binance Testnet credentials:
   ```env
   BINANCE_API_KEY=SSC
   BINANCE_API_SECRET=SSC
   ```
   *Note: You can get testnet keys by logging into https://testnet.binancefuture.com/*

## Usage Examples

Run the CLI bot using the `trade` command. You can use `--help` to see all available options:
```bash
python cli.py --help
```

### 1. Place a Market Order
Buy 0.001 BTCUSDT at the current market price.
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 2. Place a Limit Order
Sell 0.001 BTCUSDT when the price hits $65,000.
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

### 3. Place a Stop-Limit Order (Bonus)
Buy 0.001 BTCUSDT if the price triggers at $62,000, placing a limit order at $62,100.
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP --quantity 0.001 --stop-price 62000 --price 62100
```

## Logs
All actions and responses from Binance are saved to `bot.log` in the root directory. This fulfills the requirement for keeping a record of API requests, responses, and potential exceptions. You can inspect `bot.log` after executing the examples above to see the full payload responses from Binance Testnet.

## Assumptions
- The user has Python installed and knows how to set up a basic Python environment.
- The `python-binance` package accurately routes to the Futures testnet via the `testnet=True` flag and `futures_create_order` method.
- The user has sufficient testnet USDT balance to execute the requested orders.
