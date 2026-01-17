"""
------------------------------------------------------------------------
[Calls upon a function to test printing a hash table of a set of values.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-15"
------------------------------------------------------------------------
"""
#Imports
from Food_utilities import read_foods
from Hash_Set_array import Hash_Set
from functions import hash_table



#Outputs
print("The contents of 'foods.txt' are now being hashed.")
file_handle = open("foods.txt", "r", encoding="utf-8")

foods = read_foods(file_handle)

hash_table(7, foods)

hs = Hash_Set(7)

for item in foods:
    hs.insert(item)
    
file_handle.close()

    



print()
print("Here is the resulting hash table:")
print()

hs.debug()


