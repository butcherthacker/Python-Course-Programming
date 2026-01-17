"""
------------------------------------------------------------------------
[Accesses Sorted_List_array.py to test sorted list methods with food.txt items.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-11"
------------------------------------------------------------------------
"""


#Imports
from Priority_Queue_linked import Priority_Queue


queue = Priority_Queue()

print("Testing for errors with an empty queue:")
empty_queue1 = Priority_Queue()
empty_queue2 = Priority_Queue()
empty_queue3 = Priority_Queue()
empty_queue1.insert(None)

empty_queue3.combine(empty_queue1, empty_queue2)
print(f"The empty queue has {len(empty_queue1)} items.")
empty_queue5, empty_list6 = empty_queue1.split_alt()
empty_queue3.combine(empty_queue1, empty_queue2)


print()
print("Testing method eq:")
test_queue = Priority_Queue()
test_queue.insert(0)
test_queue2 = Priority_Queue()
test_queue2.insert(0)
equals = test_queue == test_queue2
print(equals)


print()
print("Testing combining two queues.")
queue1 = Priority_Queue()
queue1.insert(1)
queue1.insert(3)
queue1.insert(5)
queue1.insert(7)
queue1.insert(9)
queue2 = Priority_Queue()
queue2.insert(2)
queue2.insert(4)
queue2.insert(6)
queue2.insert(8)

queue3 = Priority_Queue()

queue3.combine(queue1, queue2)
print("The combination of both queues is:")
for item in queue3:
    print(str(item))
    
print()
print("Testing peeking at the front of the queue.")
queue_peek = queue3.peek()
print("Here is the item at the front of the queue:")
print(queue_peek)

print()
print("Testing queue front remove.")
queue_remove = queue3.remove()
print("Here is the item removed from the front of the queue:")
print(queue_remove)

print()
print("Testing queue split alt.")
queue5 = Priority_Queue()
queue5.insert(1)
queue5.insert(2)
queue5.insert(3)
queue5.insert(4)
queue5.insert(5)
queue5.insert(6)

queue6, queue7 = queue5.split_alt()
print("First queue after splitting:")
for item in queue6:
    print(str(item))

print()
print("Second queue after splitting:")
for item in queue7:
    print(str(item))

print()
print("Testing appending second queue to first queue.")
queue6._append_queue(queue7)
for item in queue6:
    print(str(item))
    
queue8 = Priority_Queue()
queue8.insert(8)
queue8.insert(9)
print()
print("Testing moving front of queue to rear.")
queue6._move_front_to_rear(queue8)
for item in queue6:
    print(str(item))
    
print()
print("Testing queue split around key value '3'.")
queue9 = Priority_Queue()
queue9.insert(1)
queue9.insert(2)
queue9.insert(3)
queue9.insert(4)
queue9.insert(5)
queue9.insert(6)

queue10, queue11 = queue9.split_key(3)
print("First queue after splitting:")
for item in queue10:
    print(str(item))

print()
print("Second queue after splitting:")
for item in queue11:
    print(str(item))