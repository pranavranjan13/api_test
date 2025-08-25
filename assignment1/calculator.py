from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from enum import Enum

app = FastAPI()

class Operation(str, Enum):
    add = "add"
    subtract = "subtract"
    multiply = "multiply"
    divide = "divide"

class CalculatorRequest(BaseModel):
    a: float
    b: float
    operation: Operation

@app.post("/calculator")
def calculator(req: CalculatorRequest):
    if req.operation == Operation.add:
        result = req.a + req.b
    elif req.operation == Operation.subtract:
        result = req.a - req.b
    elif req.operation == Operation.multiply:
        result = req.a * req.b
    elif req.operation == Operation.divide:
        if req.b == 0:
            raise HTTPException(status_code=400, detail="Division by zero is not allowed.")
        result = req.a / req.b
    else:
        # Should not reach here due to Enum, but just in case
        raise HTTPException(status_code=400, detail="Invalid operation.")

    return {"result": result}