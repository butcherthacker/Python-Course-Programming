"""
------------------------------------------------------------------------
[Calls upon the Food_utilities.py to use read_foods and print multiple foods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""


# Imports
from Food_utilities import read_foods

file_handle = open("foods.txt", "r", encoding="utf-8")


foods = read_foods(file_handle)

# Outputs
i = 0
n = len(foods)
       

while i < n:
    print(f"{foods[i]} \n")
    
    i = i + 1
