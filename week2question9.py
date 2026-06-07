#9. Write a program to ask the details of 5 books (title, author, ISBN, cost), add them in the dictionary and print them.
books = {}

for i in range(5):

    print("\nEnter details of Book", i + 1)

    title = input("Title: ")
    author = input("Author: ")
    isbn = input("ISBN: ")
    cost = input("Cost: ")

    books[title] = {
        "Author": author,
        "ISBN": isbn,
        "Cost": cost
    }

print("\nBOOK DETAILS")

for title, details in books.items():

    print("\nTitle:", title)

    for key, value in details.items():
        print(key + ":", value)