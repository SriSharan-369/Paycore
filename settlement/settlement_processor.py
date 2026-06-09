import json 
from pathlib import Path 

PROCESSED_DIR = Path("data/processed")

SETTLEMENT_DIR = Path("data/settlement")

SETTLEMENT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

SETTLEMENT_FEES={
    "Visa": 0.02,
    "Mastercard": 0.018,
    "UPI": 0.005
}

def load_transactions():

    with open(
        PROCESSED_DIR / "canonical_transactions.json",
        "r"
    ) as file:

        return json.load(file)

def calculate_settlement(transaction):
    network = transaction["network"]
    amount = transaction["amount"]

    fee_rate = (
        SETTLEMENT_FEES[network]
    )

    settlement_fee = amount * fee_rate
    net_amount = amount - settlement_fee
    return {
        **transaction,
        "settlement_fee": 
        round(settlement_fee,2),
        "net_amount": 
        round(net_amount,
              2)
    }

def main():
    transactions =( load_transactions() )
    settlement_transactions = []

    for transaction in transactions:
        settlement_transactions.append(
            calculate_settlement(transaction)
        )
    output_file = SETTLEMENT_DIR / "settlement_transactions.json"
    with open(
        output_file, "w"
    ) as file:
        json.dump(
            settlement_transactions,
            file,
            indent=4)
    
    print(
        f"Created "
        f"{len(settlement_transactions)} "
        f"settlement records"
    )
if __name__ == "__main__":
    main()