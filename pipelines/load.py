import csv
from pathlib import Path

ORDERS_CSV = Path(__file__).parent.parent / "data" / "orders.csv"


def load_orders():
    with open(ORDERS_CSV, newline="") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    orders = load_orders()
    print(f"Loaded {len(orders)} orders")
