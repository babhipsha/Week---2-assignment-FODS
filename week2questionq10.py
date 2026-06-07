#10. Create a program to ask a user to give continuous input of numbers until they like. The program should keep on segregating the user input numbers into even and odd lists separately. Once the user completes the input and opts for exiting the program, the program should display the separate list of even and odd lists in a proper format.

even_list = []
odd_list = []

while True:

    num = int(input("Enter a number: "))

    if num % 2 == 0:
        even_list.append(num)

    else:
        odd_list.append(num)

    choice = input("Do you want to continue? (yes/no): ")

    if choice.lower() == "no":
        break

print("\nEven Numbers:", even_list)
print("Odd Numbers:", odd_list)