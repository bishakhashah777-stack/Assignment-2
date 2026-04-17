"""
Write a function that accepts two parameters: a list of countries and the country to be searched. The 
function should return the index of the country if found. Otherwise, it should return the message “Not 
Found in List”. 
"""

def search_country(countries, target):
    for i in range(len(countries)):
        if countries[i] == target:
            return i
    return "Not Found in List"


country = []

n = int(input("Number of countries to be entered: "))

for i in range(n):
    entered_country = input("Enter country name: ")
    country.append(entered_country)

target = input("Enter your targeted country: ")

result = search_country(country, target)
print(result)