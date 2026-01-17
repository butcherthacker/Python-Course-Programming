"""
------------------------------------------------------------------------
[Calls upon a function that disemvowels a user inputted string.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""

# Inputs
string = str(input("Please input the string of words: "))

# Imports
from functions import dsmvwl

# Functions
out = dsmvwl(string)

# Outputs
print(f"{out}")
