#extract_api.py
import pandas as pd
import requests


def extract_api():
    try:
        url = "https://dummyjson.com/users"
        response = requests.get(url)
        data = response.json()
        df = pd.DataFrame(data["users"])
        print("API data loaded successfully.")
        return df
    except Exception as e:
        print("Error fetching API data.")
        print(e)
        return None