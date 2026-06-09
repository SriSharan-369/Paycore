from fastapi import FastAPI

app = FastAPI(title="Visa Provider")


@app.get("/transactions")
def get_transactions():

    return [
        {
            "txnId": "V1001",
            "amount": 500,
            "currency": "INR",
            "merchantCode": "M001",
            "txnTime": "2026-06-08T10:00:00"
        },
        {
            "txnId": "V1002",
            "amount": 750,
            "currency": "INR",
            "merchantCode": "M002",
            "txnTime": "2026-06-08T10:15:00"
        }
    ]