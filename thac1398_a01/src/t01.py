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

# Inputs
n = int(input("Please input the number of values in the list: "))

low = int(input("Please input the low end of the desired list value range: "))

high = int(input("Please input the high end of the desired list value range: "))

# Imports
from functions import clean_list
from functions import generate_integer_list

# Functions
rand_list = generate_integer_list(n, low, high)
print(rand_list)
clean_list(rand_list)

# Outputs


print(f"The new list without duplicates is: {rand_list}.")
