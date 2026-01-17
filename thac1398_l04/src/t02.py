"""
------------------------------------------------------------------------
[Accesses List_array.py to test inserting the contents of a list (array) into the list.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
------------------------------------------------------------------------
"""
#Imports
from List_array import List
from utilities import array_to_list



source = [0, 1, 2, 3, 4, 5]



#Outputs
print(f"The following array is being inserted into the list: {source}")

#Functions
lst = List()
array_to_list(lst, source)



#Outputs
print(f"The array has now been inserted into the list and is empty: {source}")
    

print(f"Here are the full contents of the list:")
for item in lst:
    print(item)



