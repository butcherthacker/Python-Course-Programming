"""
------------------------------------------------------------------------
[Uses the magic string method to print out formatted food items.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""
#Imports
from Food import Food


#Function
food_1 = Food("Ravioli", 8, False, 246)

food_2 = Food("Crepe", 7, True, 186)

food_3 = Food("Maple_Syrup", 0, True, 9999)


#Outputs
print(f"{food_1} \n")

print(f"{food_2} \n")

print(f"{food_3} \n")