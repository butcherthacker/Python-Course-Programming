"""
------------------------------------------------------------------------
[Accesses functions.py to test splitting the source queue into separate target queues with values
alternating into the targets.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
------------------------------------------------------------------------
"""

#Imports
from Queue_array import Queue
from functions import queue_split_alt

#Functions
source = Queue()

source.insert("Red Fish")
source.insert("Blue Fish")
source.insert("Old Fish")
source.insert("New Fish")
source.insert("Redder Fish")
source.insert("Bluer Fish")
source.insert("Older Fish")
source.insert("Newer Fish")

#Output
print(f"Here are the full contents of the queue:")
for item in source:
    print(item)

#Function
target1, target2 = queue_split_alt(source)



#Output
print("\nThe contents of the queue are being split with values alternating into the targets.")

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
