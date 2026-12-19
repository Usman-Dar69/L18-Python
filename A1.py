import math 

def add_numbers(a, b):
    return a + b
def subtract_numbers(a, b):
    return a - b
def multiply_numbers(a, b):
    return a * b
def divide_numbers(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))        
print(f"The answer when {a} and {b} are added is: {add_numbers(a, b)}")
print(f"The answer when {a} is subtracted from {b} is: {subtract_numbers(a, b)}")
print(f"The answer when {a} is multiplied by {b} is: {multiply_numbers(a, b)}")
print(f"The answer when {a} is divided by {b} is: {divide_numbers(a, b)}")
print(input("Press y/n to do just division: "))
while input().lower() == 'y':
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(f"The answer when {a} is divided by {b} is: {divide_numbers(a, b)}")
   