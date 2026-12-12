
def stats(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    highest = max(numbers)

    return total, average, highest

numbers = [10, 20, 30, 40, 50]

total, average, highest = stats(numbers)

print("Total:", total)
print("Average:", average)
print("Highest:", highest)
