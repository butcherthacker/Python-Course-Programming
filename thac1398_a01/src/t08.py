"""
------------------------------------------------------------------------
[Calls upon a function to determine the smallest, largest, total, and average of the values in a generated 2D list.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""

#Inputs
rows = int(input("Please input the number of rows for the matrix: "))
cols = int(input("Please input the number of columns for the matrix: "))
low = int(input("Please input the minimum generation value: "))
high = int(input("Please input the maximum generation value: "))
value_type = "float"

#Imports
from functions import generate_matrix_num
from functions import matrix_stats

#Functions
matrix = generate_matrix_num(rows, cols, low, high, value_type)
small, large, total, average = matrix_stats(matrix)

#Outputs
print(matrix)
print(f"""The smallest number in the matrix is: {small}
The largest number in the matrix is: {large}
The total of all numbers in the matrix is: {total}
The average of all numbers in the matrix is: {average:.2f}""")
