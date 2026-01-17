"""
------------------------------------------------------------------------
[Accesses morse.py to test the ByCode function.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-08"
------------------------------------------------------------------------
"""
#Imports
from morse import ByCode


a_code = ByCode('.-', 'A')
b_code = ByCode('-...', 'B')
c_code = ByCode('-.-.', 'C')

#Outputs
print(f"Test printing code for letter 'A': {str(a_code)}")
print(f"Test printing code for letter 'B': {str(b_code)}")
print(f"Test printing code for letter 'C': {str(c_code)}")

print(f"Testing for appropriate comparisons between letters:")

print(f"Is the code for 'A' equal to the code for 'B'?")
if a_code == b_code:
    print("Yes.")
else:
    print("No.")
    
print(f"Is the code for 'A' found before the code for 'B'?")
if a_code < b_code:
    print("Yes.")
else:
    print("No.")
    
print(f"Is the code for 'C' found before or equal the code for 'B'?")
if c_code <= b_code:
    print("Yes.")
else:
    print("No.")
    
print("Is the code for 'C' found before or equal the code for 'C'?")
if c_code <= c_code:
    print("Yes.")
else:
    print("No.")