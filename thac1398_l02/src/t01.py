"""
------------------------------------------------------------------------
[Accesses Stack_array.py to test its stack methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-19"
------------------------------------------------------------------------
"""
#Imports
from Stack_array import Stack

#Functions
stack = Stack()

#Inputs
check_empty = str(input("Check if the stack is empty? (Y/N) "))

if check_empty == "Y":
    if stack.is_empty():
        print("The stack is currently empty.")
    else:
        print("The stack is not currently empty.")


test_push = str(input("Would you like to test pushing elements onto the stack? (Y/N) "))

if test_push == "Y":
    stack.push("Thing 1")
    stack.push("Thing 2")
    stack.push("Thing 3")

if stack.is_empty():
    print("The stack is currently empty.")
else:
    print("The stack is not currently empty.")


test_peek = str(input("Would you like to peek at the top element in the stack? (Y/N) "))

if test_peek == "Y":
    print(f"The top element in the stack is: {stack.peek()}")
    
    
test_pop = str(input("Would you like to test popping the top element from the stack? (Y/N) "))

if test_pop == "Y":
    print(f"The following element has been popped from the stack: {stack.pop()}")


test_peek = str(input("Would you like to peek at the new top element in the stack? (Y/N) "))

if test_peek == "Y":
    print(f"The top element in the stack is: {stack.peek()}")