"""
------------------------------------------------------------------------
[Accesses morse.py to test the ByLetter function.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-08"
------------------------------------------------------------------------
"""
#Imports
from morse import ByLetter


a = ByLetter('A', '.-')
b = ByLetter('B', '-...')
c = ByLetter('C', '-.-.')

#Outputs
print(f"Test printing letter 'A': {str(a)}")
print(f"Test printing letter 'B': {str(b)}")
print(f"Test printing letter 'C': {str(c)}")

print(f"Testing for appropriate comparisons between letters:")

print(f"Are letters 'A' and 'B' equal?")
if a == b:
    print("Yes.")
else:
    print("No.")
    
print(f"Is letter 'A' found before letter 'B'?")
if a < b:
    print("Yes.")
else:
    print("No.")
    
print(f"Is letter 'C' found before or equal to letter 'B'?")
if c <= b:
    print("Yes.")
else:
    print("No.")
    
print(f"Is letter 'C' found before or equal to letter 'C'?")
if c <= c:
    print("Yes.")
else:
    print("No.")