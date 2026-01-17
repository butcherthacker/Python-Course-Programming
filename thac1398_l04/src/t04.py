"""
------------------------------------------------------------------------
[Accesses List_array.py to test its list methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
------------------------------------------------------------------------
"""

#Imports
from List_array import List

#Functions
lst = List()

#Inputs
check_empty = str(input("Check if the list is empty? (Y/N) "))

if check_empty == "Y":
    if lst.is_empty():
        print("The list is currently empty.")
    else:
        print("The list is not currently empty.")


test_push = str(input("Would you like to test inserting elements onto the list? (Y/N) "))

if test_push == "Y":
    test_selection = str(input("Would you like to test adding numbers or text to the list? (ABC/123) "))
    
    if test_selection == "ABC":
        lst.append("My hat is old.")
        lst.append("My teeth are gold.")
        lst.append("I have a bird.")
        lst.append("I like to hold.")
    else:
        lst.append(-1)
        lst.append(99)
        lst.append(54)
        lst.append(0.4)

if lst.is_empty():
    print("The list is currently empty.")
else:
    print("The list is not currently empty.")
    
    
list_max = str(input("Would you like to find the maximum value in the list the list? (Y/N) "))

if list_max == "Y":
    list_max  = lst.max()
    print(f"The maximum value in the list is: {list_max}")


list_min = str(input("Would you like to find the minimum value in the list the list? (Y/N) "))

if list_min == "Y":
    list_min = lst.min()
    print(f"The minimum value in the list is: {list_min}")
    
print(f"Here are the full contents of the new list:")
for item in lst:
    print(item)