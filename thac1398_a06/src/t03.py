"""
------------------------------------------------------------------------
[Program description here.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-12"
------------------------------------------------------------------------
"""

#Imports
from Deque_linked import Deque


deque = Deque()

print("Testing for errors with an empty deque:")
empty_deque1 = Deque()
empty_deque2 = Deque()
empty_deque3 = Deque()
empty_deque1.insert_front(None)
empty_deque2.insert_rear(None)
print(f"The empty queue has {len(empty_deque3)} items.")


print()
print("Testing method eq:")
test_deque = Deque()
test_deque.insert_front(0)
test_deque2 = Deque()
test_deque2.insert_front(0)
equals = test_deque == test_deque2
print(equals)


print()
print("Testing combining two deque.")
deque1 = Deque()
deque1.insert_front(1)
deque1.insert_front(2)
deque1.insert_front(3)
deque1.insert_rear(4)
deque1.insert_rear(5)
    
print()
print("Testing peeking at the front of the queue.")
front_peek = deque1.peek_front()
print("Here is the item at the front of the queue:")
print(front_peek)

print()
print("Testing peeking at the rear of the queue.")
rear_peek = deque1.peek_rear()
print("Here is the item at the rear of the queue:")
print(rear_peek)

print()
print("Testing queue front remove.")
front_remove = deque1.remove_front()
print("Here is the item removed from the front of the queue:")
print(front_remove)

print()
print("Testing queue rear remove.")
rear_remove = deque1.remove_rear()
print("Here is the item removed from the rear of the queue:")
print(rear_remove)

print("Queue after removing:")
for item in deque1:
    print(str(item))