"""
------------------------------------------------------------------------
[Accesses List_array.py to test removing the contents of the list into a list (array).]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-03"
------------------------------------------------------------------------
"""

#Imports
from List_array import List
from utilities import list_to_array

#Functions
lst = List()

lst.append("Red Fish")
lst.append("Blue Fish")
lst.append("Old Fish")
lst.append("New Fish")

target = []


#Output
print(f"Here are the full contents of the list:")
for item in lst:
    print(item)

#Function
list_to_array(lst, target)



#Output
print("\nThe contents of the list are being removed into the target array.")

#Inputs
check_empty = str(input("Check if the list is empty? (Y/N) "))

if check_empty == "Y":
    if lst.is_empty():
        print("The list is currently empty.")
    else:
        print("The list is not currently empty.")

#Output
print(f"The resulting target array is: {target}")
