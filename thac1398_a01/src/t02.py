"""
------------------------------------------------------------------------
[Calls upon a function to remove all duplicate values from a list.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""

minuend = []

subtrahend = []


# Inputs
entry_1 = int(input('Enter an integer for the first list (enter 0 to stop): '))

while entry_1 != 0:
    minuend.append(entry_1)
    entry_1 = int(
        input('Enter an integer for the first list (enter 0 to stop): '))


print(f"The first list given is: {minuend}")

entry_2 = int(
    input('Enter an integer for the second list (enter 0 to stop): '))


while entry_2 != 0:
    subtrahend.append(entry_2)
    entry_2 = int(
        input('Enter an integer for the second list (enter 0 to stop): '))

print(f"The second list given is: {subtrahend}")


# Imports
from functions import list_subtraction

# Functions
list_subtraction(minuend, subtrahend)


# Outputs
print(f"The altered first list containing no contents of the second list is: {minuend}")
