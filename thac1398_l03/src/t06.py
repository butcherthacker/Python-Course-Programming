"""
------------------------------------------------------------------------
[Accesses Priority_Queue_array.py to test removing the contents of the priority queue into a list (array).]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
#Imports
from Priority_Queue_array import Priority_Queue
from utilities import pq_to_array

#Functions
pq = Priority_Queue()

pq.insert("Red Fish")
pq.insert("Blue Fish")
pq.insert("Old Fish")
pq.insert("New Fish")

target = []


#Output
print(f"Here are the full contents of the priority queue:")
for item in pq:
    print(item)

priority_peek = str(input("Would you like to peek at the highest priority element in the queue? (Y/N) "))

if priority_peek == "Y":
    highest_priority = pq.peek()
    print(f"The highest priority element in the queue is: {highest_priority}")

#Function
pq_to_array(pq, target)



#Output
print("\nThe contents of the priority queue are being removed into the target array.")

#Inputs
check_empty = str(input("Check if the priority queue is empty? (Y/N) "))

if check_empty == "Y":
    if pq.is_empty():
        print("The priority queue is currently empty.")
    else:
        print("The priority queue is not currently empty.")

#Output
print(f"The resulting target array is: {target}")