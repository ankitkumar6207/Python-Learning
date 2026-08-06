#transform.py
import os
import pandas as pd


from utils.security import hash_card_number

def transform_data(excel_df, api_df, mysql_df, fastapi_df):

    os.makedirs("data/processed", exist_ok=True)
    
    # Excel Transformation


    excel_df = excel_df.copy()
    excel_df.columns = excel_df.columns.str.strip()
    excel_df.drop_duplicates(inplace=True)
    excel_df.dropna(subset=["Customer_ID"], inplace=True)
    excel_df.fillna("Not Available", inplace=True)

    excel_df["Transaction_Date"] = pd.to_datetime(
        excel_df["Transaction_Date"],
        errors="coerce"
    )

    excel_df["Transaction_Amount"] = pd.to_numeric(
        excel_df["Transaction_Amount"],
        errors="coerce"
    )

    excel_df["Merge_ID"] = range(1, len(excel_df) + 1)

    excel_df["Card_Number"] = excel_df["Card_Number"].apply(hash_card_number)

    excel_df.to_csv(
        "data/processed/excel_transformed.csv",
        index=False
    )



    # Public API Transformation


    api_df = api_df[["id", "firstName", "age"]]

    api_df.rename(columns={
        "id": "API_ID",
        "firstName": "Customer_Name",
        "age": "Customer_Age_API"
    }, inplace=True)

    api_df.drop_duplicates(inplace=True)

    api_df["Merge_ID"] = range(1, len(api_df) + 1)

    api_df.to_csv(
        "data/processed/api_transformed.csv",
        index=False
    )




    # MySQL Transformation
 

    mysql_df = mysql_df.copy()

    mysql_df.columns = mysql_df.columns.str.strip()

    mysql_df.drop_duplicates(inplace=True)

    mysql_df["addressLine2"].fillna("Not Available", inplace=True)

    mysql_df["state"].fillna("Not Available", inplace=True)

    mysql_df["salesRepEmployeeNumber"].fillna(0, inplace=True)

    average_credit = mysql_df.loc[
        mysql_df["creditLimit"] > 0,
        "creditLimit"
    ].mean()

    mysql_df["creditLimit"].replace(
        0,
        average_credit,
        inplace=True
    )

    mysql_df["Merge_ID"] = range(1, len(mysql_df) + 1)

    mysql_df.to_csv(
        "data/processed/mysql_transformed.csv",
        index=False
    )



    # ==========================
    # FastAPI Transformation
    # ==========================

    fastapi_df = fastapi_df.copy()

    fastapi_df.columns = fastapi_df.columns.str.strip()

    fastapi_df.drop_duplicates(inplace=True)

    fastapi_df["Merge_ID"] = range(1, len(fastapi_df) + 1)

    fastapi_df.to_csv(
        "data/processed/fastapi_transformed.csv",
        index=False
    )

    print("Transformation completed successfully.")
    print("Transformed files saved in data/processed")

    return excel_df, api_df, mysql_df, fastapi_df



