
#scheduler.py
import schedule
import time

from extraction.extract_excel import extract_excel
from extraction.extract_api import extract_api
from extraction.extract_mysql import extract_mysql
from extraction.extract_fastapi import extract_fastapi

from transformation.transform_data import transform_data
from transformation.merge_data import merge_data
from loading.load_mysql import load_mysql


def run_etl():

    print("Running ETL Pipeline...")

    excel_data = extract_excel()
    api_data = extract_api()
    mysql_data = extract_mysql()
    fastapi_data = extract_fastapi()

    excel_data, api_data, mysql_data, fastapi_data = transform_data(
        excel_data,
        api_data,
        mysql_data,
        fastapi_data
    )

    merged_data = merge_data(
        excel_data,
        api_data,
        mysql_data,
        fastapi_data
    )

    load_mysql(merged_data)

    print("ETL Completed")


schedule.every(10).seconds.do(run_etl)


print("Scheduler Started...")

while True:
    schedule.run_pending()
    time.sleep(1)