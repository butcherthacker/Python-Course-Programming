"""
------------------------------------------------------------------------
[Program description here.]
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
from functions import letter_table, do_comparisons, comparison_total

#Data
DATA3 = "ETAOINSHRDLUCMPFYWGBVKJXZQ"

#Functions
bst = BST()

for char in DATA3:
    l = Letter(char)
    bst.insert(l)

file_handle = open("miserables.txt", "r", encoding="utf-8")
do_comparisons(file_handle, bst)
total2 = comparison_total(bst)

#Outputs
letter_table(bst)

file_handle.close()