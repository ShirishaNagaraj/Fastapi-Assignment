# main.py

from fastapi import FastAPI
from middleware import exception_middleware
from controller import operations_controller

app = FastAPI()

app.middleware("http")(exception_middleware)

@app.get("/operations")
async def operations(
    a: int,
    b: int,
    age: int,
    balance: int,
    withdraw: int
):
    return await operations_controller(a, b, age, balance, withdraw)
