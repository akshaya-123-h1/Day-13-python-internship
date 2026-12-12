
# Global variable
x = 10

# Without global keyword
def change_value():
    x = 20
    print("Inside function without global:", x)

change_value()
print("Outside function:", x)


# Using global keyword
y = 10

def change_global():
    global y
    y = 20
    print("Inside function with global:", y)

change_global()
print("Outside function:", y)
