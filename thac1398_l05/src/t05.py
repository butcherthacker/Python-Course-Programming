"""
------------------------------------------------------------------------
[Calls upon a function to determine whether a given string is a palindrome using recursion.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""

#Imports
from functions import is_palindrome

#Inputs
string = str(input("Please input the string to test if it's a palindrome: "))


#Functions
palindrome = is_palindrome(string)


#Outputs
if palindrome == True:
    print(f"{string} is a palindrome.")
else:
    print(f"{string} is not a palindrome.")