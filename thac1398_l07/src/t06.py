"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the recursive reverse function.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-02"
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
    

target.reverse_r()


print("Printing the foods list after being reversed:")
for item in target:
    print(item)