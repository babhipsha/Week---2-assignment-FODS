#1. Write a program to create a function which accepts 2 numbers and displays the sum, difference, product and the remainder values.

def calculations(a, b):

    print("\n----- OUTPUT -----")
    print("Sum =", a + b)
    print("Difference =", a - b)
    print("Product =", a * b)

    if b != 0:
        print("Remainder =", a % b)

    else:
        print("Remainder cannot be calculated with 0")


# Main Program
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

calculations(num1, num2)