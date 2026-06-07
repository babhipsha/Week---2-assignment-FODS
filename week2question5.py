#5. Write a function to accept a list of names and return the sorted order of names back.

def sort_names(names):
    return sorted(names)


name_list = ["Ram", "Sita", "Hari", "Gita"]

sorted_list = sort_names(name_list)

print("Sorted Names:")
print(sorted_list)