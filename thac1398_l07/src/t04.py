"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the recursive intersection function.]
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

source1 = List()
source2 = List()
target = List()

#Outputs
print("The contents of 'foods.txt' are now being appended to the linked list.")
file_handle = open("foods.txt", "r", encoding="utf-8")

foods = read_foods(file_handle)


source1.append(foods[0])
source1.append(foods[1])
source1.append(foods[2])
source1.append(foods[3])
    

source2.append(foods[2])
source2.append(foods[3])
source2.append(foods[4])
source2.append(foods[5])
    
target.intersection_r(source1, source2)


print()
print("Here are the items appearing in both the first and second list:")
for item in target:
    print(item)

source3 = List()
source4 = List()
target2 = List()

source3.append(foods[0])
source3.append(foods[1])
source3.append(foods[2])
source3.append(foods[3])
    

source4.append(foods[4])
source4.append(foods[5])
source4.append(foods[6])
source4.append(foods[7])
    
target2.intersection_r(source3, source4)


print()
print("Here are the items appearing in both the second and third list:")
for item in target2:
    print(item)