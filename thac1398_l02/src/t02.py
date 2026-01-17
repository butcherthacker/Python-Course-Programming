"""
------------------------------------------------------------------------
[Accesses Stack_array.py to test pushing the contents of a list (array) onto a stack.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-19"
------------------------------------------------------------------------
"""
#Imports
from Stack_array import Stack
from utilities import array_to_stack



source = [0, 1, 2, 3, 4, 5]



#Outputs
print(f"The following array is being pushed onto the stack: {source}")

#Functions
stack = Stack()
array_to_stack(stack, source)


#Outputs
print(f"The array has now been pushed onto the stack and is empty: {source}")


print(f"Here are the full contents of the stack:")
for item in stack:
    print(item)

