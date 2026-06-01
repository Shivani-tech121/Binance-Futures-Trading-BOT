import csv

buy_price = None
total_pnl = 0

with open("trade_history.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)

        if row["side"] == "BUY":
            buy_price = float(row["price"])

        elif row["side"] == "SELL" and buy_price:
            sell_price = float(row["price"])

            pnl = sell_price - buy_price

            print("BUY :", buy_price)
            print("SELL:", sell_price)
            print("P/L :", pnl)
            print("----------------")

            total_pnl += pnl
            buy_price = None

print("TOTAL P/L =", total_pnl)
