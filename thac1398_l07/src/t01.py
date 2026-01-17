"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the recursive linear search function.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-01"
------------------------------------------------------------------------
"""
#Imports
from Food_utilities import read_foods
from List_linked import List



target = List()

#Outputs
print("The contents of 'foods.txt' are now being appended to the linked list.")
file_handle = open("foods.txt", "r", encoding="utf-8")

foods = read_foods(file_handle)

for item in foods:
    target.append(item)
    

    
print("Searching for the food item at index 4:")
previous, current, index = target._linear_search_r(foods[4])

print()
print(f"""The previous food is:
{previous._value}""")

print()
print(f"""The current food is:
{current._value}""")

print()
print(f"The index of the food object is: {index}")
