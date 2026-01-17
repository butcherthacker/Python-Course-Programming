"""
------------------------------------------------------------------------
[Calls upon utilities.py to test all stack methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-19"
------------------------------------------------------------------------
"""

#Imports
from Stack_array import Stack
from utilities import stack_test

#Functions
source = Stack()

#Outputs
print("Test for all stack methods with an empty list:")
source = Stack()
stack_test(source)


source = ["Green", "Eggs", "And", "Ham"]



#Outputs
print(f"The following array is being pushed onto the stack: {source}")


print("Test for all of the stack methods:")
stack_test(source)

