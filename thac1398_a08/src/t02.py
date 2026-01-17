"""
------------------------------------------------------------------------
[Accesses Sorted_List_array.py to test sorted list methods with food.txt items.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""
# Imports
from BST_linked import BST
from Letter import Letter
from functions import do_comparisons
from functions import comparison_total

#Data
DATA1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DATA2 = "MFTCJPWADHKNRUYBEIGLOQSVXZ"
DATA3 = "ETAOINSHRDLUCMPFYWGBVKJXZQ"

#Functions
bst1 = BST()
bst2 = BST()
bst3 = BST()

for char in DATA1:
    l = Letter(char)
    bst1.insert(l)
    
for char in DATA2:
    l = Letter(char)
    bst2.insert(l)
    
for char in DATA3:
    l = Letter(char)
    bst3.insert(l)


file_handle = open("miserables.txt", "r", encoding="utf-8")
do_comparisons(file_handle, bst1)
total_1 = comparison_total(bst1)
file_handle = open("miserables.txt", "r", encoding="utf-8")
do_comparisons(file_handle, bst2)
total_2 = comparison_total(bst2)
file_handle = open("miserables.txt", "r", encoding="utf-8")
do_comparisons(file_handle, bst3)
total_3 = comparison_total(bst3)
file_handle.close()

#Outputs
print("Comparing by order: ABCDEFGHIJKLMNOPQRSTUVWXYZ")
print(f"{total_1}")
print("------------------------------------------------------------")
print("Comparing by order: MFTCJPWADHKNRUYBEIGLOQSVXZ")
print(f"{total_2}")
print("------------------------------------------------------------")
print("Comparing by order: ETAOINSHRDLUCMPFYWGBVKJXZQ")
print(f"{total_3}")
print("------------------------------------------------------------")