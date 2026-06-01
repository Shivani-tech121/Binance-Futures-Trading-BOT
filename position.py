from client import client

positions = client.futures_position_information()

for p in positions:
    if float(p["positionAmt"]) != 0:
        print(p)