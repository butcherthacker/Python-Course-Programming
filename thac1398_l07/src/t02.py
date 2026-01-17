"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the _linear_search method.]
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
target2 = List()
target3 = List()

#Outputs
print("The contents of 'foods.txt' are now being appended to the linked list.")
file_handle = open("foods.txt", "r", encoding="utf-8")

foods = read_foods(file_handle)

for item in foods:
    target.append(item)
    
    
for item in foods:
    target2.append(item)
    
for item in range(6):
    target3.append(item)
    

same = target.is_identical(target2)

if same == True:
    print("The first and second list are identical.")
else:
    print("The first and second list are not identical.")
    
    
same = target.is_identical(target3)

if same == True:
    print("The first and third list are identical.")
else:
    print("The first and third list are not identical.")