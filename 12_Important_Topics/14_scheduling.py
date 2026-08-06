# Scheduling means running a task automatically at a specific time or interval.

# use of scheduling 
#     Daily backup
#     Send emails every morning
#     Run ETL pipeline every hour


import schedule
import time

def job():
    print("Running ETL Job")

schedule.every(5).seconds.do(job)
schedule.every().day.at("02:00").do(run_etl)

while True:
    schedule.run_pending()
    time.sleep(1)
    

# instead of schedule we will use 
#     apache airflow 
#     cron jobs 
#     prefect


import schedule
import time
def backup():
    print("Database Backup Completed")
schedule.every(5).seconds.do(backup)
while True:
    schedule.run_pending()
    time.sleep(1)

