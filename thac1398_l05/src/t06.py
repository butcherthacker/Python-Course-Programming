"""
------------------------------------------------------------------------
[Calls upon a function to copy elements of a bag to a set using recursion.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""
#Imports
from functions import bag_to_set

#Inputs
bag = []
input1 = str(input("Please input the first value to add to the list ('!' to stop): "))
while input1 != '!':
    bag.append(input1)
    input1 = str(input("Please input the next value to add to the list ('!' to stop): "))


#Functions
new_set = bag_to_set(bag)


#Outputs
print(f"The given list is: {bag}. The resulting set is: {new_set}.")