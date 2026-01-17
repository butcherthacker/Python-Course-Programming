"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the count, max, and min methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-15"
------------------------------------------------------------------------
"""

#Imports
from List_linked import List

#Functions
target = List()

target.append(99)
target.append(99)
target.append(5)
target.append(4)
target.append(3)
target.append(2)
target.append(1)

count_99 = target.count(99)

list_max = target.max()

list_min = target.min()

#Outputs
print(f"Here are the full contents of the list:")
for item in target:
    print(item)


print(f"The number '99' appears in the list {count_99} times")

print(f"The maximum value in the list is: {list_max}")

print(f"The minimum value in the list is: {list_min}")
