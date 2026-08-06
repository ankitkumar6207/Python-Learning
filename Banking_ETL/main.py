#main.py
from extraction.extract_excel import extract_excel
from extraction.extract_api import extract_api
from extraction.extract_mysql import extract_mysql
from extraction.extract_fastapi import extract_fastapi

from transformation.transform_data import transform_data
from transformation.merge_data import merge_data

from loading.load_mysql import load_mysql
from utils.logger import logger


logger.info("ETL Pipeline Started")

excel_data = extract_excel()
logger.info("Excel data extracted")

api_data = extract_api()
logger.info("API data extracted")

mysql_data = extract_mysql()
logger.info("MySQL data extracted")

fastapi_data = extract_fastapi()
logger.info("FastAPI data extracted")

excel_data, api_data, mysql_data, fastapi_data = transform_data(
    excel_data,
    api_data,
    mysql_data,
    fastapi_data
)

logger.info("Transformation completed")

merged_data = merge_data(
    excel_data,
    api_data,
    mysql_data,
    fastapi_data
)

logger.info("Data merged")

load_mysql(merged_data)

logger.info("Data loaded into MySQL")

logger.info("ETL Pipeline Finished")

print("\nETL Pipeline Completed Successfully.")

