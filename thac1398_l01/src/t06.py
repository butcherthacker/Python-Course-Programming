"""
------------------------------------------------------------------------
[Calls upon the Food_utilities.py to use write_foods and write contents to a new foods text file.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-12"
------------------------------------------------------------------------
"""

#Imports
from Food_utilities import read_foods
from Food_utilities import write_foods
file_handle_1 = open("foods.txt", "r", encoding="utf-8")
file_handle_2 = open("new_foods.txt", "w", encoding="utf-8")


#Functions
foods = read_foods(file_handle_1)
write_foods(file_handle_2, foods)

#Outputs
print("The contents of foods.txt have been copied over to new_foods.txt.")