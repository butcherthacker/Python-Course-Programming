"""
------------------------------------------------------------------------
[Calls upon the Food_utilities.py to print the average number of calories for all foods of a given origin.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-20"
------------------------------------------------------------------------
"""

#Imports
from Food import Food
from Food_utilities import calories_by_origin
from Food_utilities import read_foods
file_handle = open("foods.txt", "r", encoding="utf-8")
foods = read_foods(file_handle)

#Functions
origin_list = Food.origins()

#Inputs
print(origin_list)
origin = int(input("Please input the origin you wish to look for: "))

#Functions
by_origin = calories_by_origin(foods, origin)


# Outputs
print(f"The average calorie count of all foods from the requested origin is {by_origin}.")