"""
------------------------------------------------------------------------
[Calls upon Food_utilities.py to print the average number of calories for specific foods lists.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-20"
------------------------------------------------------------------------
"""
#Imports
from Food_utilities import average_calories
from Food_utilities import read_foods
from Food_utilities import get_vegetarian
file_handle = open("foods.txt", "r", encoding="utf-8")
foods = read_foods(file_handle)

#Function
avg_1 = average_calories(foods)
v_foods = get_vegetarian(foods)
avg_2 = average_calories(v_foods)

#Outputs
print(f"The average calorie count of all foods in 'foods.txt' is {avg_1}.")
print(f"The average calorie count of all vegetarian foods in 'foods.txt' is {avg_2}.")


