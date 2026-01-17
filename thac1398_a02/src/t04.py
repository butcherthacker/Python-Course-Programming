"""
------------------------------------------------------------------------
[Calls upon the Food_utilities.py to print a formatted table of all foods in foods.txt.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-20"
------------------------------------------------------------------------
"""

#Imports
from Food_utilities import food_table
from Food_utilities import read_foods
file_handle = open("foods.txt", "r", encoding="utf-8")
foods = read_foods(file_handle)


# Functions
food_table(foods)