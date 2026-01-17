"""
------------------------------------------------------------------------
[Calls upon a Sorts_Deque_linked to test the gnome sort algorithm.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-29"
------------------------------------------------------------------------
"""

#Imports
from Sorts_Deque_linked import Sorts
from Deque_linked import Deque

#Functions
a = Deque()
b = Deque()
c = Deque()
d = Deque()
a_values = [9, 2, 332, 1, 4, 99, 143]
b_values = []
c_values = [1, 2, 3, 4, 5, 6, 7, 8]
d_values = [8, 7, 6, 5, 4, 3, 2, 1]

for value in a_values:
    a.insert_front(value)
    
for value in b_values:
    b.insert_front(value)
    
for value in c_values:
    c.insert_front(value)
    
for value in d_values:
    d.insert_front(value)

Sorts.gnome_sort(a)
Sorts.gnome_sort(b)
Sorts.gnome_sort(c)
Sorts.gnome_sort(d)

#Outputs
print("Here is the first value in the linked list 'a' after the gnome sort algorithm:")
print(a._front._value)

print("Here is the last value in the linked list 'a' after the gnome sort algorithm:")
print(a._rear._value)

print("Here is the full resulting list 'a' after the gnome sort algorithm:")
print(*a, sep=', ')

print()
print("Here is the first value in the linked list 'b' after the gnome sort algorithm:")
print(b._front)

print("Here is the last value in the linked list 'b' after the gnome sort algorithm:")
print(b._rear)

print("Here is the full resulting list 'b' after the gnome sort algorithm:")
print(*b, sep=', ')

print()
print("Here is the first value in the linked list 'c' after the gnome sort algorithm:")
print(c._front._value)

print("Here is the last value in the linked list 'c' after the gnome sort algorithm:")
print(c._rear._value)

print("Here is the full resulting list 'c' after the gnome sort algorithm:")
print(*c, sep=', ')

print()
print("Here is the first value in the linked list 'd' after the gnome sort algorithm:")
print(d._front._value)

print("Here is the last value in the linked list 'd' after the gnome sort algorithm:")
print(d._rear._value)

print("Here is the full resulting list 'd' after the gnome sort algorithm:")
print(*d, sep=', ')