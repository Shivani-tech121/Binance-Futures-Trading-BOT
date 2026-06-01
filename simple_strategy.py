from client import client
from trade_logger import log_trade
import time

prices = []
last_price = None

while True:
    price = float(
        client.futures_symbol_ticker(symbol="BTCUSDT")["price"]
    )

    print("BTC:", price)
    prices.append(price)
    if len(prices) > 20:
        prices.pop(0)

    if len(prices) >= 20:

     short_ma = sum(prices[-5:]) / 5

     long_ma = sum(prices) / 20

     print("Short MA:", short_ma)
     print("Long MA:", long_ma)

     if short_ma > long_ma:
        print("BUY SIGNAL")
        log_trade("BTCUSDT","BUY",price,0.001)

     elif short_ma < long_ma:
        print("SELL SIGNAL")
        log_trade("BTCUSDT","SELL",price,0.001)

    time.sleep(10)