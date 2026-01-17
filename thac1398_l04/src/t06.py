"""
------------------------------------------------------------------------
[Accesses List_array.py to test its list methods with food data.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
------------------------------------------------------------------------
"""
#Imports
from Food_utilities import read_foods
from utilities import list_test
from List_array import List



target = List()

#Outputs
print("Test for all list methods with an empty list:")
list_test(target)


print("The contents of 'foods.txt' are now being appended to the list.")
file_handle = open("foods.txt", "r", encoding="utf-8")

foods = read_foods(file_handle)

for item in foods:
    target.append(item)

#Outputs
list_test(target)