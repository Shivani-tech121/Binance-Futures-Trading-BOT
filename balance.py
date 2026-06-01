from client import client


balance = client.futures_account_balance()

for asset in balance:
    print(asset)