"""
------------------------------------------------------------------------
[Calls upon a function to calculate a given number being raised to a given power using recursion.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""

#Imports
from functions import to_power

#Inputs
base = int(input("Please input the base value to calculate with: "))

power = int(input("Please input the power you wish to raise the base value to: "))


#Functions
ans = to_power(base, power)


#Outputs
print(f"{base} to the power of {power} is {ans}.")
    