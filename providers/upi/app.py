from fastapi import FastAPI

app = FastAPI(title="UPI Provider")


@app.get("/transactions")
def get_transactions():

    return [
        {
            "refId": "UPI1001",
            "amt": 250,
            "curr": "INR",
            "merchant": "M020",
            "timestamp": "2026-06-08T10:10:00"
        }
    ]