"""
------------------------------------------------------------------------
[Calls upon a function to test if a given string is a palindrome.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""

#Imports
from functions import is_palindrome_stack

#Inputs
string = input("Please enter a string for testing: ")

palindrome = is_palindrome_stack(string)

if palindrome == True:
    print(f"'{string}' is a palindrome.")
    
else:
    print(f"'{string}' is not a palindrome.")
    