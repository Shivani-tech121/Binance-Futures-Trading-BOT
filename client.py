from dotenv import load_dotenv
from binance.client import Client
import os

load_dotenv()

client = Client(
    os.getenv("API_KEY"),
    os.getenv("API_SECRET"),
    testnet=True
)

