"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the _linear_search method.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-15"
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
    
    
previous, current, index = target._linear_search(foods[9])
print("Doing a linear search for the 10th foods item.")
print(f"""Here is the previous node value:
{previous._value}""")
print(f"""Here is the current node value:
{current._value}""")
print(f"Here is the index of the node: {index}")

