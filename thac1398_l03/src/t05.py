"""
------------------------------------------------------------------------
[Accesses Priority_Queue_array.py to test inserting the contents of a list (array) into the priority queue.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
#Imports
from Priority_Queue_array import Priority_Queue
from utilities import array_to_pq
from utilities import priority_queue_test



source = [0, 1, 2, 3, 4, 5]



#Outputs
print(f"The following array is being inserted into the queue: {source}")

#Functions
pq = Priority_Queue()
array_to_pq(pq, source)



#Outputs
print(f"The array has now been inserted into the priority queue and is empty: {source}")

priority_peek = str(input("Would you like to peek at the highest priority element in the queue? (Y/N) "))

if priority_peek == "Y":
    highest_priority = pq.peek()
    print(f"The highest priority element in the queue is: {highest_priority}")
    

priority_queue_test(pq)

