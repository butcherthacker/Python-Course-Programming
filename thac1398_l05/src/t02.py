"""
------------------------------------------------------------------------
[Calls upon a function to find the greatest common denominator between two given numbers using recursion.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""
#Imports
from functions import gcd

#Inputs
m_value = int(input("Please input the first value to calculate the greatest common denominator with: "))

n_value = int(input("Please input the second value to calculate the greatest common denominator with: "))


#Functions
ans = gcd(m_value, n_value)


#Outputs
print(f"The greatest common denominator of {m_value} and {n_value} is {ans}.")
    
