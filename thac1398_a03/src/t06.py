"""
------------------------------------------------------------------------
[Calls upon a function to evaluate a given postfix expression.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
#Imports
from functions import postfix

#Inputs
string = input("Please enter a string for testing: ")

#Functions
answer = postfix(string)

#Outputs
print(f"'{string}' evaluates to: {answer}.")