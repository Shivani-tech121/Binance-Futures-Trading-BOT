Binance Futures Trading Bot

Overview

This project is a Python-based Binance Futures Trading Bot developed using the Binance Futures Testnet API. The bot can fetch live cryptocurrency prices, check account balances, track positions, place market orders, close positions, generate trading signals, log trades, calculate profit/loss, and maintain trade history.

Features

- Binance Futures Testnet API Integration
- Live BTCUSDT Price Tracking
- Futures Account Balance Monitoring
- Open Position Tracking
- Market Buy and Sell Orders
- Close Existing Positions
- Trade Logging
- CSV-based Trade History Storage
- Profit and Loss (P/L) Calculation
- Moving Average Trading Strategy
- Command Line Interface (CLI)
- Input Validation
- Error Handling and Logging

#Project Structure

trading-bot/

├── bot/

│ ├── client.py

│ ├── balance.py

│ ├── price.py

│ ├── position.py

│ ├── orders.py

│ ├── close_position.py

│ ├── simple_strategy.py

│ ├── trade_logger.py

│ ├── pnl.py

│ ├── validators.py

│ ├── logging_config.py

│ └── init.py

├── logs/

│ └── trading.log

├── trade_history.csv

├── cli.py

├── requirements.txt

├── README.md

└── .env

##Installation

1. Clone the repository

git clone <repository-url>

2. Navigate to the project directory

cd trading-bot

3. Install dependencies

pip install -r requirements.txt

##Environment Variables

Create a .env file in the project root directory and add:

API_KEY=your_binance_api_key

API_SECRET=your_binance_api_secret

##Running the Project

Check Balance

python bot/balance.py

##Get Live BTC Price

python bot/price.py

##View Open Positions

python bot/position.py

##Place Market Order

python bot/orders.py

##Close Position

python bot/close_position.py

##Run Trading Strategy

python bot/simple_strategy.py

##Calculate Profit/Loss

python bot/pnl.py

##Use CLI

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

##Logging

All trading activities are stored in:

logs/trading.log

##Trade History

All generated trades are stored in:

trade_history.csv

##Technologies Used

- Python
- Binance Futures Testnet API
- python-binance
- python-dotenv
- CSV
- Logging Module
- Command Line Interface (CLI)

