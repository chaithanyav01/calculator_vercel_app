from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Union
import math

# Import calculator functions from main.py
from main import add, subtract, multiply, divide, ceil, floor, sqrt, power, percentage

# Create FastAPI instance
app = FastAPI(
    title="Calculator API",
    description="A simple calculator API with basic mathematical operations",
    version="1.0.0"
)

# Pydantic models for request bodies
class TwoNumbersRequest(BaseModel):
    x: float
    y: float

class OneNumberRequest(BaseModel):
    x: float

class PercentageRequest(BaseModel):
    percentage: float
    value: float

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Calculator API is running!", "version": "1.0.0"}

# Addition endpoint
@app.post("/add")
async def add_numbers(request: TwoNumbersRequest):
    """Add two numbers"""
    result = add(request.x, request.y)
    return {"operation": "addition", "x": request.x, "y": request.y, "result": result}

# Subtraction endpoint
@app.post("/subtract")
async def subtract_numbers(request: TwoNumbersRequest):
    """Subtract second number from first number"""
    result = subtract(request.x, request.y)
    return {"operation": "subtraction", "x": request.x, "y": request.y, "result": result}

# Multiplication endpoint
@app.post("/multiply")
async def multiply_numbers(request: TwoNumbersRequest):
    """Multiply two numbers"""
    result = multiply(request.x, request.y)
    return {"operation": "multiplication", "x": request.x, "y": request.y, "result": result}

# Division endpoint
@app.post("/divide")
async def divide_numbers(request: TwoNumbersRequest):
    """Divide first number by second number"""
    result = divide(request.x, request.y)
    if isinstance(result, str) and "Error" in result:
        raise HTTPException(status_code=400, detail=result)
    return {"operation": "division", "x": request.x, "y": request.y, "result": result}

# Ceiling endpoint
@app.post("/ceil")
async def ceil_number(request: OneNumberRequest):
    """Get ceiling of a number"""
    result = ceil(request.x)
    return {"operation": "ceiling", "x": request.x, "result": result}

# Floor endpoint
@app.post("/floor")
async def floor_number(request: OneNumberRequest):
    """Get floor of a number"""
    result = floor(request.x)
    return {"operation": "floor", "x": request.x, "result": result}

# Square root endpoint
@app.post("/sqrt")
async def sqrt_number(request: OneNumberRequest):
    """Get square root of a number"""
    result = sqrt(request.x)
    if isinstance(result, str) and "Error" in result:
        raise HTTPException(status_code=400, detail=result)
    return {"operation": "square_root", "x": request.x, "result": result}

# Power endpoint
@app.post("/power")
async def power_numbers(request: TwoNumbersRequest):
    """Raise first number to the power of second number"""
    result = power(request.x, request.y)
    return {"operation": "power", "base": request.x, "exponent": request.y, "result": result}

# Percentage endpoint
@app.post("/percentage")
async def percentage_calculation(request: PercentageRequest):
    """Calculate percentage of a value"""
    result = percentage(request.percentage, request.value)
    return {"operation": "percentage", "percentage": request.percentage, "value": request.value, "result": result}

# GET endpoints for simple operations (alternative approach)
@app.get("/add/{x}/{y}")
async def add_numbers_get(x: float, y: float):
    """Add two numbers via GET request"""
    result = add(x, y)
    return {"operation": "addition", "x": x, "y": y, "result": result}

@app.get("/subtract/{x}/{y}")
async def subtract_numbers_get(x: float, y: float):
    """Subtract second number from first number via GET request"""
    result = subtract(x, y)
    return {"operation": "subtraction", "x": x, "y": y, "result": result}

@app.get("/multiply/{x}/{y}")
async def multiply_numbers_get(x: float, y: float):
    """Multiply two numbers via GET request"""
    result = multiply(x, y)
    return {"operation": "multiplication", "x": x, "y": y, "result": result}

@app.get("/divide/{x}/{y}")
async def divide_numbers_get(x: float, y: float):
    """Divide first number by second number via GET request"""
    result = divide(x, y)
    if isinstance(result, str) and "Error" in result:
        raise HTTPException(status_code=400, detail=result)
    return {"operation": "division", "x": x, "y": y, "result": result}

@app.get("/sqrt/{x}")
async def sqrt_number_get(x: float):
    """Get square root of a number via GET request"""
    result = sqrt(x)
    if isinstance(result, str) and "Error" in result:
        raise HTTPException(status_code=400, detail=result)
    return {"operation": "square_root", "x": x, "result": result}

@app.get("/power/{x}/{y}")
async def power_numbers_get(x: float, y: float):
    """Raise first number to the power of second number via GET request"""
    result = power(x, y)
    return {"operation": "power", "base": x, "exponent": y, "result": result}

if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8001))
    uvicorn.run(app, host="0.0.0.0", port=port)
