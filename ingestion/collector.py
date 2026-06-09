import json
import requests

from pathlib import Path
from datetime import datetime 

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

PROVIDERS= {
    "visa": "http://localhost:8001/transactions",
    "mastercard": "http://localhost:8002/transactions",
    "upi": "http://localhost:8003/transactions"
}

def collect_provider(provider_name, url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        transactions= response.json()
        enriched_transactions = []

        for transaction in transactions:
            enriched_transactions.append(
                {
                    "source_system": provider_name,
                    "ingestion_timestamp": datetime.utcnow().isoformat(),
                    "payload": transaction
                }
            )
        output_file = RAW_DIR / f"{provider_name}.json"

        with open(output_file, "w") as file:
            json.dump(
                enriched_transactions, 
                file,
                indent=4
            )
        
        print(f"{provider_name} collected successfully")

    except Exception as error:

        print(
            f"Failed Collectinng "
            f"{provider_name}: {error}"
        )

def main():
    for provider, url in PROVIDERS.items():

        collect_provider(
            provider, 
            url
        )

if __name__ == "__main__":
    main()