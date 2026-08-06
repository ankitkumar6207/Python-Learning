#merge_data.py
import os
import pandas as pd


def merge_data(excel_df, api_df, mysql_df, fastapi_df):

    merged_df = pd.merge(
        excel_df,
        api_df,
        on="Merge_ID",
        how="left"
    )

    merged_df = pd.merge(
        merged_df,
        mysql_df,
        on="Merge_ID",
        how="left"
    )

    merged_df = pd.merge(
        merged_df,
        fastapi_df,
        on="Merge_ID",
        how="left"
    )

    merged_df.rename(columns={
        "country": "Customer_Country",
        "City": "Customer_City",
        "State": "Customer_State",
        "Customer_ID_x": "Customer_ID",
        "Customer_ID_y": "FastAPI_Customer_ID"
      }, inplace=True)

    os.makedirs("data/processed", exist_ok=True)

    merged_df.to_csv(
        "data/processed/final_merged_data.csv",
        index=False
    )

    print("Data merged successfully.")

    return merged_df

