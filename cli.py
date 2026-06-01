import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

if args.type.upper() == "LIMIT" and args.price is None:
    raise ValueError(
        "Price is required when order type is LIMIT"
    )

print("Order Request Summary")
print(f"Symbol: {args.symbol}")
print(f"Side: {args.side}")
print(f"Type: {args.type}")
print(f"Quantity: {args.quantity}")

if args.price:
    print(f"Price: {args.price}")