"""
------------------------------------------------------------------------
[Program description here.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-12"
------------------------------------------------------------------------
"""
#Imports
from Priority_Queue_array import Priority_Queue
from utilities import priority_queue_test
from Food_utilities import read_food

pq = Priority_Queue()

#Outputs
print("Test for all queue methods with an empty list:")
source = Priority_Queue()
priority_queue_test(source)
print()

print("The contents of 'foods.txt' are now being inserted into the priority queue.")
file_handle = open("foods.txt", "r", encoding="utf-8")

for line in file_handle:
    food = read_food(line)
    pq.insert(food)

#Outputs
priority_queue_test(pq)
