"""
------------------------------------------------------------------------
[Calls upon a function to count the number of vowels in a string using recursion.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""

#Imports
from functions import vowel_count

#Inputs
string = str(input("Please input the string to count the vowels in: "))


#Functions
count = vowel_count(string)


#Outputs
print(f"The number of vowels in {string} is: {count}")
    