import json
import requests

from pathlib import Path


RAW_DIR = Path("data/raw")

RAW_DIR.mkdir(
    parents=True,
    exist_ok=True
)

def collect_merchant():

    response = requests.get(
        "http://localhost:8004/transactions"
    )

    response.raise_for_status()

    transactions = response.json()

    output_file = (
        RAW_DIR /
        "merchant.json"
    )

    with open(
        output_file,
        "w"
    ) as file:

        json.dump(
            transactions,
            file,
            indent=4
        )

    print(
        "Merchant data collected"
    )

if __name__ == "__main__":
    collect_merchant()