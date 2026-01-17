"""
------------------------------------------------------------------------
[Accesses List_linked.py to test the peek and remove methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-15"
------------------------------------------------------------------------
"""
#Imports
from Food_utilities import read_foods
from List_linked import List



target = List()

#Outputs
print("The contents of 'foods.txt' are now being appended to the linked list.")
file_handle = open("foods.txt", "r", encoding="utf-8")

foods = read_foods(file_handle)

for item in foods:
    target.append(item)
   
peek_item = target.peek()

remove_item = target.remove(foods[0])

print(f"""The first item in the list is:
{peek_item}""")


print(f"""{remove_item}
has now been removed from the list.""")

peek_item = target.peek()

print(f"""The first item in the list is now:
{peek_item}""")

