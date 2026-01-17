"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the find, index and _contains_ methods.]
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
    

item_search = target.find(foods[9])

item_index = target.index(foods[10])

contains_item = foods[11] in target
    
print(f"""Searching for the 10th food item:
{item_search}""")
print(f"Here is the index of the 11th food item: {item_index}")
print(f"Checking to see if the list contains a 12th food item: {contains_item}")
