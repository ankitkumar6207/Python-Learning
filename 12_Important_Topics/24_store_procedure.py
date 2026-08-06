# store procedure 
# indexing in db 
# python scripts
# python db 


# python db using mysql-connector-python
# python db using sqlalchemy 

pip install mysql-connector-python

#check the connection whether it is connected or not 
import mysql.connector
try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ankit@123",
        database="classicmodels"
    )
    if connection.is_connected():
        print("Database Connected Successfully")
except Exception as e:
    print("Error:", e)
finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("Connection Closed")



# Fetch data from the db
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ankit@123",
    database="classicmodels"
)

cursor = connection.cursor()#dictionary=True : it will give data in dictionary
query = "SELECT * FROM customers"
cursor.execute(query)
rows = cursor.fetchall()
for row in rows:
    print(row)
cursor.close()
connection.close()



#fetch only one row of data 
cursor.execute("SELECT * FROM customers")
row = cursor.fetchone()
print(row)


#fetch limited rows 
cursor.execute("SELECT * FROM customers")
rows = cursor.fetchmany(5)
for row in rows:
    print(row)


#insert data 
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ankit@123",
    database="classicmodels"
)
cursor = connection.cursor()
query = """
INSERT INTO customers(
customerNumber,
customerName,
contactLastName,
contactFirstName,
phone,
addressLine1,
city,
country
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
"""
values = (
5001,
"ABC Pvt Ltd",
"Kumar",
"Ankit",
"9999999999",
"Main Road",
"Ranchi",
"India"
)
cursor.execute(query, values)
connection.commit()
print("Inserted Successfully")
cursor.close()
connection.close()




#update data 
query = """
UPDATE customers
SET city=%s
WHERE customerNumber=%s
"""
values = ("Bangalore", 5001)
cursor.execute(query, values)
connection.commit()
print("Updated")



#delete data 
query = """
UPDATE customers
SET city=%s
WHERE customerNumber=%s
"""
values = ("Bangalore", 5001)
cursor.execute(query, values)
connection.commit()
print("Updated")



#  python db using sqlalchemy and mysql-connector-python
# pip install sqlalchemy mysql-connector-python

from sqlalchemy import create_engine

engine = create_engine(
    "mysql+mysqlconnector://root:Ankit@123@localhost:3306/classicmodels"
)
try:
    with engine.connect() as conn:
        print("Database Connected Successfully!")
except Exception as e:
    print("Error:", e)



#fetch data 
from sqlalchemy import create_engine, text

engine = create_engine(
    "mysql+mysqlconnector://root:Ankit@123@localhost:3306/classicmodels"
)

with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM customers"))

    for row in result:
        print(row)


# read data into pandas df 
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "mysql+mysqlconnector://root:Ankit@123@localhost:3306/classicmodels"
)

df = pd.read_sql("SELECT * FROM customers", engine)

print(df.head())




        
        



