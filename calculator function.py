
# Addition function
def add(a, b):
    return a + b

# Subtraction function
def subtract(a, b):
    return a - b

# Multiplication function
def multiply(a, b):
    return a * b

# Division function
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

# Get input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Display operations
print("Addition:", add(num1, num2))
print("Subtraction:", subtract(num1, num2))
print("Multiplication:", multiply(num1, num2))
print("Division:", divide(num1, num2))
