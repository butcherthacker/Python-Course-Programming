"""
------------------------------------------------------------------------
[Calls upon the Food_utilities.py to search for foods based on origin, maximum calories,
and if the dish is vegetarian.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-20"
------------------------------------------------------------------------
"""

#Imports
from Food import Food
from Food_utilities import food_search
from Food_utilities import read_foods

file_handle = open("foods.txt", "r", encoding="utf-8")
foods = read_foods(file_handle)

#Function
origin_list = Food.origins()

#Inputs
print(origin_list)
origin = int(input("Please input the origin you wish to look for: "))
max_cals = int(input("Please input the maximum number of calories you wish to include: "))
is_veg = str(input("Would you like the food to be vegetarian? (Y/N) "))

if is_veg == 'Y':
    is_veg = True
else:
    is_veg = False

#Functions
results = food_search(foods, origin, max_cals, is_veg)


# Outputs
print()
print("Here are all the foods in 'foods.txt' meeting the criteria listed:\n")
i = 0
n = len(results)
       

while i < n:
    print(f"{results[i]} \n")
    
    i = i + 1
