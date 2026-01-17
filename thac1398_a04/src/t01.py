"""
------------------------------------------------------------------------
[Accesses Queue_circular.py to test its queue methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
------------------------------------------------------------------------
"""
#Imports
from Queue_circular import Queue

#Functions
queue = Queue()

#Inputs
check_empty = str(input("Check if the queue is empty? (Y/N) "))

if check_empty == "Y":
    if queue.is_empty():
        print("The queue is currently empty.")
    else:
        print("The queue is not currently empty.")


test_push = str(input("Would you like to test inserting elements into the circular queue? (Y/N) "))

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
    print(f"The first element in the queue is: {top_element}")
    
    
test_pop = str(input("Would you like to test removing the top element from the queue? (Y/N) "))

if test_pop == "Y":
    top_element = queue.remove()
    print(f"The following element has been removed from the queue: {top_element}")


test_peek = str(input("Would you like to peek at the new top element in the queue? (Y/N) "))

if test_peek == "Y":
    top_element = queue.peek()
    print(f"The top element in the queue is: {top_element}")
    
test_equal = str(input("Would you like to test comparing to a second circular queue? (Y/N) "))

if test_equal == "Y":
    
    queue2 = Queue()
    queue2.insert("Thing 2")
    queue2.insert("Thing 3")
    queue2.insert("Thing 1")
    

    
    if queue == queue2:
        print("The two queues are equal.")
        
    else:
        print("The two queues are not equal.")
        test_equal = str(input("Would you like to reinsert the missing value and compare the queues again? (Y/N) "))
        
        if test_equal == "Y":
            queue.insert("Thing 1")
            equals = queue == queue2
            if equals == True:
                print("The two queues are equal.")
        
            else:
                print("The two queues are not equal.")
print()
print(f"""The first queue contains: {queue._values}.
The front of the first queue is at position '{queue._front}' and its rear is at position '{queue._rear}'.
""")
print(f"""The second queue contains: {queue2._values}.
The front of the second queue is at position '{queue2._front}' and its rear is at position '{queue2._rear}'.""")
    
