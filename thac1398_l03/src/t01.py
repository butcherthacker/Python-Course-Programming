"""
------------------------------------------------------------------------
[Accesses Queue_array.py to test its queue methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
#Imports
from Queue_array import Queue

#Functions
queue = Queue()

#Inputs
check_empty = str(input("Check if the queue is empty? (Y/N) "))

if check_empty == "Y":
    if queue.is_empty():
        print("The queue is currently empty.")
    else:
        print("The queue is not currently empty.")


test_push = str(input("Would you like to test inserting elements onto the queue? (Y/N) "))

if test_push == "Y":
    queue.insert("Thing 1")
    queue.insert("Thing 2")
    queue.insert("Thing 3")

if queue.is_empty():
    print("The queue is currently empty.")
else:
    print("The queue is not currently empty.")


test_peek = str(input("Would you like to peek at the top element in the queue? (Y/N) "))

if test_peek == "Y":
    top_element = queue.peek()
    print(f"The top element in the queue is: {top_element}")
    
    
test_pop = str(input("Would you like to test removing the top element from the queue? (Y/N) "))

if test_pop == "Y":
    top_element = queue.remove()
    print(f"The following element has been removed from the queue: {top_element}")


test_peek = str(input("Would you like to peek at the new top element in the queue? (Y/N) "))

if test_peek == "Y":
    top_element = queue.peek()
    print(f"The top element in the queue is: {top_element}")