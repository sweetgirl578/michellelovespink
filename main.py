#This is the second time i am doing python I am tired.
print("Hello,World!")
print("I am writing python.")     
name = "Michelle"
age ="14"
height = "5'9"
is_a_student = True
print(name)
print(age)
print(height)
name2 = "Hansel"
course_name ="Python Automation"
batch_number = 1
is_morning_class = True
student_names = ["David", "Chizaram", "Oma", "Chioma"]
instructor = {"name": "Samuel", "role": "teacher"}
print(course_name)
print(batch_number)
print(is_morning_class)
print(student_names)
print(instructor)
def greet(name="unknown"):
    message = f"Hello, {name}! Welcome to python."
    return message




greet()
print(greet())


def calculate_total(price, quantity=1, discount=0):
    """
    Calculate total price after discount.
    discount is a percentage (e.g., 10 means 10%)
    """
    subtotal = price * quantity
    discount_amount = subtotal * (discount / 100)
    total = subtotal - discount_amount
    return  total

age = 15
age = 20
age = 43

if age >= 18:
    print("You are an adult.")
elif age >= 13:
    print("You are a teenager.")
else:
    print("You are a child.")  


# import random
# import math 
# import datetime

# print(random.randint(1, 50))

# print(math.sqrt(25))

# print(datetime.datetime.now())

# print(random.random)

from random import choice,choices, sample

students =["Michelle","Hansel", "Chima","Janelle"]

print(choices(students,k=2))

from datetime import date

print(date.today())


    


