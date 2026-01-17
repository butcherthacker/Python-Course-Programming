"""
------------------------------------------------------------------------
[Accesses List_array.py to test combining the contents of two lists (array) into a single list.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
#Imports
from List_array import List
from utilities import array_to_list



source1 = [0, 2, 4, 6, 8, 10]
source2 = [1, 3, 5, 7, 9]



#Outputs
print(f"""The following arrays are being combined into a single list:
{source1}
{source2}""")

#Functions
lst1 = List()
lst2 = List()
array_to_list(lst1, source1)
array_to_list(lst2, source2)
target = List()
target.combine(lst1, lst2)



#Outputs
print(f"""The arrays have now been combined into the list and are now empty:
{source1}
{source2}""")

print(f"Here are the full contents of the new list:")
for item in target:
    print(item)

