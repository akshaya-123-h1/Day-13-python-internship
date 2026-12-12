
# First function using return
def add(a, b):
    return a + b

result = add(10, 20)
print("Sum using return:", result)

# Using the returned result in another calculation
total = result + 50
print("After adding 50:", total)


# Second function using print
def add_print(a, b):
    print(a + b)

result2 = add_print(10, 20)
print("Result using print:", result2)

# Using the result in another calculation
total2 = result2 + 50
print("After adding 50:", total2)
