"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the _getitem_ and _setitem_ methods.]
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
   
item_at_index_0 = target[0]

target[0] = "Maple Syrup"


print(f"""Item at index 0:
{item_at_index_0}""")


print(f"New item at index 0: {target[0]}")