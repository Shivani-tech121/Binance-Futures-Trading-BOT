from logging_config import logger
from client import client

try:
    order = client.futures_create_order(
        symbol="BTCUSDT",
        side="BUY",
        type="MARKET",
        quantity=0.001
    )

    print("Order placed successfully!")
    print(order)

    logger.info(f"Order placed: {order}")

except Exception as e:
    print("Error:", e)
    logger.error(str(e))
