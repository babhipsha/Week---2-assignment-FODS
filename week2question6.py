#6. Write a function to accept 2 parameters, one is the list of cities and another is the city that the user wants to search. The function should search the city in the list of cities and return the index of the list where the city is available. If the city is not available, the program should return a proper message.

def search_city(cities, city_name):

    if city_name in cities:
        return cities.index(city_name)

    else:
        return -1


cities = ["Kathmandu", "Pokhara", "Butwal", "Biratnagar"]

search = input("Enter city name to search: ")

result = search_city(cities, search)

if result != -1:
    print(search, "found at index", result)

else:
    print(search, "not found in the list.")