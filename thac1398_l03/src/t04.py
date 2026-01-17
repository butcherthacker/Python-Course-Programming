"""
------------------------------------------------------------------------
[Accesses Priority_Queue_array.py to test its queue methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""

#Imports
from Priority_Queue_array import Priority_Queue

#Functions
pq = Priority_Queue()

#Inputs
check_empty = str(input("Check if the priority queue is empty? (Y/N) "))

if check_empty == "Y":
    if pq.is_empty():
        print("The queue is currently empty.")
    else:
        print("The queue is not currently empty.")


test_push = str(input("Would you like to test inserting elements onto the queue? (Y/N) "))

if test_push == "Y":
    test_selection = str(input("Would you like to test inserting with numbers or text? (ABC/123) "))
    
    if test_selection == "ABC":
        pq.insert("My hat is old.")
        pq.insert("My teeth are gold.")
        pq.insert("I have a bird")
        pq.insert("I like to hold.")
    else:
        pq.insert(-1)
        pq.insert(99)
        pq.insert(54)
        pq.insert(0.4)

if pq.is_empty():
    print("The queue is currently empty.")
else:
    print("The queue is not currently empty.")


priority_peek = str(input("Would you like to peek at the highest priority element in the queue? (Y/N) "))

if priority_peek == "Y":
    highest_priority = pq.peek()
    print(f"The highest priority element in the queue is: {highest_priority}")
    
    
priority_remove = str(input("Would you like to test removing the highest priority element from the queue? (Y/N) "))

if priority_remove == "Y":
    highest_priority = pq.remove()
    print(f"The following element has been removed from the queue: {highest_priority}")


priority_peek = str(input("Would you like to peek at the new highest priority element in the queue? (Y/N) "))

if priority_peek == "Y":
    highest_priority = pq.peek()
    print(f"The top element in the queue is: {highest_priority}")