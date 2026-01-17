"""
------------------------------------------------------------------------
[Accesses morse.py and BST_linked.py to test decoding Morse code into a regular string.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-08"
------------------------------------------------------------------------
"""
#Imports
from BST_linked import BST
from morse import fill_code_bst
from morse import decode_morse
from morse import DATA3

bst = BST()

fill_code_bst(bst, DATA3)

morse_code = "-.-. --- --- .-.. \n -.-. --- --- .-.."

string = decode_morse(bst, morse_code)

#Outputs
print(f"""The string of Morse code:
'{morse_code}'""")
print(f"The string decoded out of Morse code: '{string}'")