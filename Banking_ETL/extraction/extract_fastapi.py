
#extract_fastapi.py
import os
import pandas as pd
import requests


def extract_fastapi():
    try:
        url = "http://127.0.0.1:8000/customers"

        response = requests.get(url)
        data = response.json()
        df = pd.DataFrame(data)
        os.makedirs("data/api_data", exist_ok=True)

        df.to_csv("data/api_data/fastapi_data.csv", index=False)

        print("FastAPI data loaded successfully.")
        return df

    except Exception as e:
        print("Error reading FastAPI data.")
        print(e)
        return None

