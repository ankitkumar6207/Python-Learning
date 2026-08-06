

from fastapi import FastAPI

app = FastAPI()


customers = [
    {
        "Customer_ID": 1,
        "City": "Mumbai",
        "State": "Maharashtra"
    },
    {
        "Customer_ID": 2,
        "City": "Delhi",
        "State": "Delhi"
    },
    {
        "Customer_ID": 3,
        "City": "Bangalore",
        "State": "Karnataka"
    },
    {
        "Customer_ID": 4,
        "City": "Kolkata",
        "State": "West Bengal"
    },
    {
        "Customer_ID": 5,
        "City": "Hyderabad",
        "State": "Telangana"
    }
]


@app.get("/customers")
def get_customers():
    return customers
