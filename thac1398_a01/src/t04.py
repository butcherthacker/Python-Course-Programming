"""
------------------------------------------------------------------------
[Calls upon a function to evaluate the contents of a file by counting the numbers
of different character types.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""
# Inputs
file_number = int(
    input("Enter the number of the file you wish to work with: "))

if file_number == 1:
    file = "addresses.txt"

elif file_number == 2:
    file = "numbers.txt"


elif file_number == 3:
    file = "students.txt"

else:
    file = "wilde.txt"


# Imports
from functions import file_analyze
file_handle = open(file, "r", encoding="utf-8")


# Functions
upp, low, dig, whi, rem = file_analyze(file_handle)
file_handle.close()


# Outputs
print(f"""The number of upper-case letters in the file: {upp}
The number of lower-case letters in the file: {low}
The number of digits in the file: {dig}
The number of white-space characters in the file: {whi}
The number of other characters in the file: {rem}""")
