#calulator which performs add subtract multiply and divide operations ceil floor sqrt power and percentage

import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def ceil(x):
    return math.ceil(x)

def floor(x):
    return math.floor(x)

def sqrt(x):
    if x < 0:
        return "Error! Square root of negative number."
    return math.sqrt(x)

def power(x, y):
    return x ** y

def percentage(x, y):
    return (x / 100) * y
