"""
------------------------------------------------------------------------
[Accesses Queue_array.py to test determining whether two queues are equal.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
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


test_equal = str(input("Would you like to test comparing to a second queue? (Y/N) "))

if test_equal == "Y":
    
    queue2 = Queue()
    queue2.insert("Thing 2")
    queue2.insert("Thing 3")
    queue2.insert("Thing 1")
    
    if queue == queue2:
        print("The two queues are equal.")
        
    else:
        print("The two queues are not equal.")
    
    print(f"Here are the full contents of the first queue:")
    for item in queue:
        print(item)
    
    print(f"Here are the full contents of the second queue:")
    for item in queue2:
        print(item)


test_equal = str(input("Would you like to test comparing to a third queue? (Y/N) "))

if test_equal == "Y":
    
    queue3 = Queue()
    queue3.insert("Thing 1")
    queue3.insert("Thing 2")
    queue3.insert("Thing 3")
    
    if queue == queue3:
        print("The two queues are equal.")
        
    else:
        print("The two queues are not equal.")
    
    print(f"Here are the full contents of the first queue:")
    for item in queue:
        print(item)
    
    print(f"Here are the full contents of the third queue:")
    for item in queue3:
        print(item)

    


