"""
------------------------------------------------------------------------
[Calls upon a function to determine if a given year is a leap year.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""

# Inputs
year = int(input("Please input the year being examined: "))

# Imports
from functions import is_leap_year
result = is_leap_year(year)

# Outputs
if result == True:
    print(f"The year {year} is a leap year!")

else:
    print(f"The year {year} is not a leap year.")
