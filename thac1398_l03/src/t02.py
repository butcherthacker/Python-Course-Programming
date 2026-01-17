"""
------------------------------------------------------------------------
[Accesses Queue_array.py to test inserting the contents of a list (array) into the queue.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
#Imports
from Queue_array import Queue
from utilities import array_to_queue
from utilities import queue_test



source = [0, 1, 2, 3, 4, 5]



#Outputs
print(f"The following array is being inserted into the queue: {source}")

#Functions
queue = Queue()
array_to_queue(queue, source)



#Outputs
print(f"The array has now been inserted into the queue and is empty: {source}")
    

queue_test(queue)



