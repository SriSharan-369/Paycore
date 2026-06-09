import json
from pathlib import Path


SETTLEMENT_DIR = Path("data/settlement")
RAW_DIR = Path("data/raw")
RECON_DIR = Path("data/reconciliation")

RECON_DIR.mkdir(parents=True, exist_ok=True)


def load_json(path):
    with open(path, "r") as file:
        return json.load(file)


def reconcile():

    settlement_records = load_json(
        SETTLEMENT_DIR / "settlement_transactions.json"
    )

    merchant_records = load_json(
        RAW_DIR / "merchant.json"
    )

    merchant_lookup = {
        r["transaction_id"]: r
        for r in merchant_records
    }

    results = []

    tolerance = 0.01  # 1%

    for record in settlement_records:

        transaction_id = record["transaction_id"]
        settlement_amount = record["net_amount"]

        merchant_record = merchant_lookup.get(transaction_id)

        if merchant_record is None:
            results.append({
                "transaction_id": transaction_id,
                "network": record["network"],
                "settlement_amount": settlement_amount,
                "merchant_amount": None,
                "status": "MISSING"
            })
            continue

        merchant_amount = merchant_record["amount"]

        if abs(settlement_amount - merchant_amount) <= tolerance * settlement_amount:
            status = "MATCH"
        else:
            status = "MISMATCH"

        results.append({
            "transaction_id": transaction_id,
            "network": record["network"],
            "settlement_amount": settlement_amount,
            "merchant_amount": merchant_amount,
            "status": status
        })

    output_file = RECON_DIR / "reconciliation_report.json"

    with open(output_file, "w") as file:
        json.dump(results, file, indent=4)

    matches = sum(1 for r in results if r["status"] == "MATCH")
    mismatches = sum(1 for r in results if r["status"] == "MISMATCH")
    missing = sum(1 for r in results if r["status"] == "MISSING")

    print(f"Matches: {matches}")
    print(f"Mismatches: {mismatches}")
    print(f"Missing: {missing}")


if __name__ == "__main__":
    reconcile()