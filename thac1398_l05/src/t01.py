"""
------------------------------------------------------------------------
[Calls upon a function to test a simple recursive function using recursion.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""
#Imports
from functions import recurse

#Inputs
x_value = int(input("Please input the x value to be recursed: "))

y_value = int(input("Please input the y value to be recursed: "))


#Functions
ans = recurse(x_value, y_value)


#Outputs
print(f"The recursed answer is: {ans}")
    
