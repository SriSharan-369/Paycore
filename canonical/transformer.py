import json
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(
    parents=True,
    exist_ok=True
)

def transform_visa(payload):
    return {
        "transaction_id": payload["txnId"],
        "network": "Visa",
        "amount": payload["amount"],
        "currency": payload["currency"],
        "merchant_id": payload["merchantCode"],
        "transaction_time": payload["txnTime"]
    }

def transform_mastercard(payload):
    return {
        "transaction_id": payload["transaction_id"],
        "network": "Mastercard",
        "amount": payload["value"],
        "currency": payload["currency_code"],
        "merchant_id": payload["merchant_id"],
        "transaction_time": payload["transaction_time"]
    }

def transform_upi(payload):
    return {
        "transaction_id": payload["refId"],
        "network": "UPI",
        "amount": payload["amt"],
        "currency": payload["curr"],
        "merchant_id": payload["merchant"],
        "transaction_time": payload["timestamp"]
    }

def transform_record(record):
    source = record["source_system"]
    payload = record["payload"]

    if source == "visa":
        return transform_visa(payload)
    elif source == "mastercard":
        return transform_mastercard(payload)
    elif source == "upi":
        return transform_upi(payload)
    else:
        raise ValueError(f"Unsupported source system: {source}")

def load_json(path):
    with open(path, "r") as file:
        return json.load(file)

def main():
    canonical_transformations = []
    files=[
        "visa.json",
        "mastercard.json",
        "upi.json"
    ]

    for filename in files:
        records=load_json(RAW_DIR / filename)
        for record in records:
            canonical_transaction=(
                transform_record(record)
            )

            canonical_transformations.append(
                canonical_transaction
            )

    output_file = PROCESSED_DIR / "canonical_transactions.json"
    with open(output_file, "w") as file:
        json.dump(
            canonical_transformations, 
            file,
            indent=4
        )
    print(f"Created "
          f"{len(canonical_transformations)} "
          f"canonical transactions"
        )
if __name__ == "__main__":
    main()