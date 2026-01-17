"""
------------------------------------------------------------------------
[Accesses morse.py and BST_linked.py to test filling the best with letter data.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-08"
------------------------------------------------------------------------
"""

#Imports
from BST_linked import BST
from morse import fill_letter_bst
from morse import DATA1

bst = BST()

fill_letter_bst(bst, DATA1)

#Outputs
print("Printing the contents of the BST:")
for item in bst:
    print(item)



