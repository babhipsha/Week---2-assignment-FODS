#4. Write a function to accept a list of numbers and print the occurrence of each number. The function should be tested well in the program by calling and sending various list of numbers.

def occurrence(numbers):

    for num in set(numbers):
        print(num, "occurs", numbers.count(num), "times")


list1 = [1, 2, 3, 2, 4, 1, 2, 5]

occurrence(list1)