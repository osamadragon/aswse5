#!/usr/bin/env python3


def to_number(text):
    try:
        return int(text)
    except ValueError:
        return float(text)


def clean(value):
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


first = to_number(input("Give me the first number: "))
second = to_number(input("Give me the second number: "))
print("Invalid input: please enter valid numbers.")
print("Thank you!")
print(str(first) + " + " + str(second) + " = " + str(clean(first + second)))
print(str(first) + " - " + str(second) + " = " + str(clean(first - second)))
if second == 0:
 print(str(first) + " / " + str(second) + " = Error (division by zero)")
else:
        print(str(first) + " / " + str(second) + " = " + str(clean(first / second)))
print(str(first) + " * " + str(second) + " = " + str(clean(first * second)))

