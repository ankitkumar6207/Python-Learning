#loading


from sqlalchemy import create_engine
def load_mysql(merged_df):
    try:
        username = "root"
        password = "Root123$"
        host = "localhost"
        database = "banking_etl"

        engine = create_engine(
            f"mysql+mysqlconnector://{username}:{password}@{host}/{database}"
        )

        merged_df.to_sql(
            name="clean_transactions",
            con=engine,
            if_exists="replace",
            index=False
        )

        print("Data loaded into MySQL successfully.")

    except Exception as e:
        print("Error loading data into MySQL.")
        print(e)



