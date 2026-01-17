"""
------------------------------------------------------------------------
[Calls upon a Sorts_List_linked to test a base 10 radix sort.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-29"
------------------------------------------------------------------------
"""
#Imports
from Sorts_List_linked import Sorts
from List_linked import List

#Functions

a = List()
b = List()
c = List()
d = List()
a_values = [9, 2, 332, 1, 4, 99, 143]
b_values = []
c_values = [1, 2, 3, 4, 5, 6, 7, 8]
d_values = [8, 7, 6, 5, 4, 3, 2, 1]

for value in a_values:
    a.append(value)
    
for value in b_values:
    b.append(value)
    
for value in c_values:
    c.append(value)
    
for value in d_values:
    d.append(value)

Sorts.radix_sort(a)
Sorts.radix_sort(b)
Sorts.radix_sort(c)
Sorts.radix_sort(d)

#Outputs
print("Here is the first value in the linked list 'a' after the base 10 radix sort:")
print(a._front._value)

print("Here is the last value in the linked list 'a' after the base 10 radix sort:")
print(a._rear._value)

print("Here is the full resulting list 'a' after the base 10 radix sort:")
print(*a, sep=', ')

print()
print("Here is the first value in the linked list 'b' after the base 10 radix sort:")
print(b._front)

print("Here is the last value in the linked list 'b' after the base 10 radix sort:")
print(b._rear)

print("Here is the full resulting list 'b' after the base 10 radix sort:")
print(*b, sep=', ')

print()
print("Here is the first value in the linked list 'c' after the base 10 radix sort:")
print(c._front._value)

print("Here is the last value in the linked list 'c' after the base 10 radix sort:")
print(c._rear._value)

print("Here is the full resulting list 'c' after the base 10 radix sort:")
print(*c, sep=', ')

print()
print("Here is the first value in the linked list 'd' after the base 10 radix sort:")
print(d._front._value)

print("Here is the last value in the linked list 'd' after the base 10 radix sort:")
print(d._rear._value)

print("Here is the full resulting list 'd' after the base 10 radix sort:")
print(*d, sep=', ')