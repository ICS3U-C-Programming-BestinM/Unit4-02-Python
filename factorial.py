#!/usr/bin/env python3
# Created by: [Bestin]
# Created on:19 Nov 2025
# This program compares two numbers and tells the user which one is larger.


def main():
    print("Number Comparison Program")

    try:
        # Input
        number1 = float(input("Enter the first number: "))
        number2 = float(input("Enter the second number: "))

        # Comparison
        if number1 > number2:
            print("The first number is larger.")
        elif number1 < number2:
            print("The second number is larger.")
        else:
            print("Both numbers are equal.")
    except ValueError:
        print("Invalid input. Please enter numeric values.")


if __name__ == "__main__":
    main()
