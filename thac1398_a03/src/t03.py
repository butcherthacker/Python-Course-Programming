"""
------------------------------------------------------------------------
[Calls upon a function to reverse the contents of a stack.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""

#Imports
from functions import stack_reverse
from Stack_array import Stack

#Functions
stack = Stack()

stack.push("Red Fish")
stack.push("Blue Fish")
stack.push("Old Fish")
stack.push("New Fish")

#Output
print(f"Here are the full contents of the stack:")
for item in stack:
    print(item)

#Function
stack_reverse(stack)



#Output
print("\nThe contents of the stack are being reversed.")

print(f"Here are the full contents of the reversed stack:")
for item in stack:
    print(item)