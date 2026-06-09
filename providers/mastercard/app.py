from fastapi import FastAPI

app = FastAPI(title="Mastercard Provider")


@app.get("/transactions")
def get_transactions():

    return [
        {
            "transaction_id": "MC1001",
            "value": 1000,
            "currency_code": "INR",
            "merchant_id": "M010",
            "transaction_time": "2026-06-08T10:05:00"
        }
    ]