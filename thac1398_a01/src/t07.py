"""
------------------------------------------------------------------------
[Calls upon a function to return the maximum absolute difference between adjacent values in a list.]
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
from functions import max_diff
from functions import generate_integer_list

# Functions
rand_list = generate_integer_list(n, low, high)
md = max_diff(rand_list)

# Outputs
print(rand_list)
print(f"The maximum difference between adjacent list values is: {md}.")
