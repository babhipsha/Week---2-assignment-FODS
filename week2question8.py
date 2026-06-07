#8. Write a program to accept a list of numbers from the user and should return a list by removing the duplicate values, if any.

numbers = input("Enter numbers separated by space: ").split()

unique_numbers = list(set(numbers))

print("\nList after removing duplicates:")
print(unique_numbers)