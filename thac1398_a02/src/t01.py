"""
------------------------------------------------------------------------
[Calls upon Food_utilities.py to print a list of foods for a given origin.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-20"
------------------------------------------------------------------------
"""
#Imports
from Food_utilities import by_origin
from Food_utilities import read_foods
from Food import Food

file_handle = open("foods.txt", "r", encoding="utf-8")
foods = read_foods(file_handle)

#Function
origin_list = Food.origins()


#Inputs
print(origin_list)
origin = int(input("Please input the origin you wish to look for: "))



#Function
o_foods = by_origin(foods, origin)


# Outputs
i = 0
n = len(o_foods)
       

while i < n:
    print(f"{o_foods[i]} \n")
    
    i = i + 1