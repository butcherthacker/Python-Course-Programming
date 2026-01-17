"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the recursive alternating split function.]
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
    

    
print("Spitting the list by alternating indices:")
even, odd = target.split_alt_r()


print()
print("The first list with all even items:")
for item in even:
    print(item)

print()
print("The second list with all odd items:")
for item in odd:
    print(item)



