"""
------------------------------------------------------------------------
[Calls upon the Food_utilities.py to use get_vegetarioan and print all vegetarian food options.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-12"
------------------------------------------------------------------------
"""

#Imports
from Food_utilities import read_foods
from Food_utilities import get_vegetarian
file_handle = open("foods.txt", "r", encoding="utf-8")


#Functions
foods = read_foods(file_handle)
vegetarian = get_vegetarian(foods)

# Outputs
i = 0
n = len(vegetarian)
       

while i < n:
    print(f"{vegetarian[i]} \n")
    
    i = i + 1