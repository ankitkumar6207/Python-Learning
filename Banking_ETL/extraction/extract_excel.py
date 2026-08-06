
#extract_excel.py
import pandas as pd


def extract_excel():
    try:
        file_path = "data/raw/Banking_ETL_Data.xlsx"

        df = pd.read_excel(file_path)

        print("Excel data loaded successfully.")
        print("Total Records :", len(df))

        return df

    except Exception as e:
        print("Error while reading Excel File")
        print(e)



