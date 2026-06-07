# #2. Write a program to create separate functions for below mentioned mathematical calculations which would return the values back to the program. The functions should accept the 2 numbers which are inputs from the user and passed to them. The program should display the output in a proper format.
# I. Addition
# II. Subtraction
# III. Multiplication
# IV. Division
# V. Modulo division
# VI. Floor division

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

def modulo_division(a, b):
    return a % b

def floor_division(a, b):
    return a // b


# Main Program
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("\n----- OUTPUT -----")
print("Addition =", addition(num1, num2))
print("Subtraction =", subtraction(num1, num2))
print("Multiplication =", multiplication(num1, num2))

if num2 != 0:
    print("Division =", division(num1, num2))
    print("Modulo Division =", modulo_division(num1, num2))
    print("Floor Division =", floor_division(num1, num2))
else:
    print("Division by zero is not allowed.")