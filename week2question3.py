#3. Write a program to create a function which will accept a parameter and return the factorial of the number. The output should be displayed in a proper format.

def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    return fact


num = int(input("Enter a number: "))

if num < 0:
    print("Factorial does not exist for negative numbers.")
else:
    print("Factorial of", num, "=", factorial(num))