"""
------------------------------------------------------------------------
[Accesses morse.py and BST_linked.py to test turning a string into Morse code.]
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
from morse import encode_morse
from morse import DATA2

bst = BST()

fill_letter_bst(bst, DATA2)

string = "A PERSON IS A PERSON NO MATTER HOW SMALL"

morse_code = encode_morse(bst, string)

#Outputs
print(f"The original string: '{string}'")
print(f"""The string encoded into Morse code:
'{morse_code}'""")

