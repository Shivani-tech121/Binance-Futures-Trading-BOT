from client import client

positions = client.futures_position_information()

for p in positions:
    if p["symbol"] == "BTCUSDT":
        qty = float(p["positionAmt"])

        if qty > 0:
            order = client.futures_create_order(
                symbol="BTCUSDT",
                side="SELL",
                type="MARKET",
                quantity=abs(qty)
            )
            print("LONG position closed")

        elif qty < 0:
            order = client.futures_create_order(
                symbol="BTCUSDT",
                side="BUY",
                type="MARKET",
                quantity=abs(qty)
            )
            print("SHORT position closed")

        else:
            print("No open position")