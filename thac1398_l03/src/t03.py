"""
------------------------------------------------------------------------
[Accesses Queue_array.py to test removing the contents of the queue into a list (array).]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""

#Imports
from Queue_array import Queue
from utilities import queue_to_array

#Functions
queue = Queue()

queue.insert("Red Fish")
queue.insert("Blue Fish")
queue.insert("Old Fish")
queue.insert("New Fish")

target = []


#Output
print(f"Here are the full contents of the queue:")
for item in queue:
    print(item)

#Function
queue_to_array(queue, target)



#Output
print("\nThe contents of the queue are being removed into the target array.")

#Inputs
check_empty = str(input("Check if the queue is empty? (Y/N) "))

if check_empty == "Y":
    if queue.is_empty():
        print("The queue is currently empty.")
    else:
        print("The queue is not currently empty.")

#Output
print(f"The resulting target array is: {target}")
