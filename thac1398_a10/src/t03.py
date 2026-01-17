"""
------------------------------------------------------------------------
[Calls upon a Sorts_array to test a gnome sort algorithm.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-29"
------------------------------------------------------------------------
"""

#Imports
from Sorts_array import Sorts

#Functions
a = [9, 2, 332, 1, 4, 99, 143]
b = []
c = [1, 2, 3, 4, 5, 6, 7, 8]
d = [8, 7, 6, 5, 4, 3, 2, 1]

Sorts.gnome_sort(a)
Sorts.gnome_sort(b)
Sorts.gnome_sort(c)
Sorts.gnome_sort(d)

#Outputs
print("Here is the resulting list 'a' after the gnome sort algorithm:")
print(a)

print("Here is the resulting list 'b' after the gnome sort algorithm:")
print(b)

print("Here is the resulting list 'c' after the gnome sort algorithm:")
print(c)

print("Here is the resulting list 'd' after the gnome sort algorithm:")
print(d)
