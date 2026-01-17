"""
------------------------------------------------------------------------
[Calls upon the Food_utilities.py to use read_foods and print multiple foods.]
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
from Food_utilities import read_food

stack = Stack()

#Outputs
print("Test for all stack methods with an empty list:")
source = Stack()
stack_test(source)
print()

print("The contents of 'foods.txt' are now being pushed onto the stack.")
file_handle = open("foods.txt", "r", encoding="utf-8")

for line in file_handle:
    food = read_food(line)
    stack.push(food)

#Outputs
stack_test(stack)
