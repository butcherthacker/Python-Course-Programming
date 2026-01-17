"""
------------------------------------------------------------------------
[Calls upon a function to determine if name is a valid Python variable name.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""

# Inputs
name = str(input("Please input the suggested Python variable name: "))

# Imports
from functions import is_valid

# Functions
valid = is_valid(name)


# Outputs
if valid == True:
    print(f"This would be a valid Python variable name.")
else:
    print(f"This would not be a valid Python variable name.")
