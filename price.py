from client import client
price = client.futures_symbol_ticker(symbol="BTCUSDT")

print("BTC Price:", price["price"])