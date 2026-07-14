def add(a, b):
    return a + b

print(add(3,5))

def subtract(a, b):
    return a - b
print(subtract(14, 2))

def multiply(a,b):
    return a * b
print(multiply(5,2))

def divide(a , b ):
    return a/b
print(divide(30,5))

def calculate_average(*numbers):
    return sum(numbers) / len(numbers)


print(calculate_average(*[7,7,5,54,3]))