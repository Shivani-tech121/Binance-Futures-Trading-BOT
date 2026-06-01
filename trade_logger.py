import csv
import os

def log_trade(symbol, side, price, quantity):

    file_exists = os.path.isfile("trade_history.csv")

    with open("trade_history.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "symbol",
                "side",
                "price",
                "quantity"
            ])

        writer.writerow([
            symbol,
            side,
            price,
            quantity
        ])