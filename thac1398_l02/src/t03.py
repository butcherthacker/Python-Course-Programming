"""
------------------------------------------------------------------------
[Accesses Stack_array.py to test pop the contents of the stack into a list (array).]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-19"
------------------------------------------------------------------------
"""

#Imports
from Stack_array import Stack
from utilities import stack_to_array

#Functions
stack = Stack()

stack.push("Red Fish")
stack.push("Blue Fish")
stack.push("Old Fish")
stack.push("New Fish")

target = []


#Output
print(f"Here are the full contents of the stack:")
for item in stack:
    print(item)

#Function
stack_to_array(stack, target)



#Output
print("\nThe contents of the array are being popped into the target array.")

#Inputs
check_empty = str(input("Check if the stack is empty? (Y/N) "))

if check_empty == "Y":
    if stack.is_empty():
        print("The stack is currently empty.")
    else:
        print("The stack is not currently empty.")

#Output
print(f"The resulting target array is: {target}")
