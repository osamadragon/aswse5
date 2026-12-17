#!/usr/bin/env python3

try:
    age = int(input("Please tell me your age: "))
except ValueError:
    print("Invalid input: please enter a valid age.")
else:
    print("You are currently " + str(age) + " years old.")
    print("In 10 years, you'll be " + str(age + 10) + " years old.")
    print("In 20 years, you'll be " + str(age + 20) + " years old.")
    print("In 30 years, you'll be " + str(age + 30) + " years old.")

