from fastapi import FastAPI

app = FastAPI()

merchant_transactions = [

    {
        "transaction_id": "V1001",
        "amount": 500
    },

    {
        "transaction_id": "V1002",
        "amount": 450
    },

    {
        "transaction_id": "MC1001",
        "amount": 1000
    },

    {
        "transaction_id": "UPI1001",
        "amount": 250
    }
]


@app.get("/transactions")
def get_transactions():

    return merchant_transactions