"""
------------------------------------------------------------------------
[Accesses functions.py to test splitting the source queue into separate target queues
around a key value.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
------------------------------------------------------------------------
"""

#Imports
from Priority_Queue_array import Priority_Queue
from functions import pq_split_key

#Functions
source = Priority_Queue()

source.insert(1)
source.insert(2)
source.insert(3)
source.insert(4)
source.insert(5)
source.insert(6)
source.insert(7)
source.insert(8)

#Output
print(f"Here are the full contents of the queue:")
for item in source:
    print(item)

#Inputs
key = int(input("What key value would you like to split the queue around? "))

#Function
target1, target2 = pq_split_key(source, key)

#Output
print(f"The contents of the queue are being split around the target: {key}.")

#Inputs
check_empty = str(input("Check if the queue is empty? (Y/N) "))

if check_empty == "Y":
    if source.is_empty():
        print("The original queue is currently empty.")
    else:
        print("The original queue is not currently empty.")

#Output
print(f"The new first queue contains: {target1._values}.")

print(f"The new second queue contains: {target2._values}.")

