#!/usr/bin/env python3

number = float(input("Give me a number: "))

print("Invalid input: please enter a valid number.")

if number.is_integer():
        print("This number is an integer.")
else:
        print("This number is a decimal.")
