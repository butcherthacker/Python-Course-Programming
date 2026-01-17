"""
------------------------------------------------------------------------
[Calls upon a function to sum the contents of two 2D matrices that have the same number of rows and columns.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""

#Inputs
rows = int(input("Please input the number of rows for the matrices: "))
cols = int(input("Please input the number of columns for the matrices: "))
low_1 = int(input("Please input the minimum generation value for the first matrix: "))
high_1 = int(input("Please input the maximum generation value for the first matrix: "))


low_2 = int(input("Please input the minimum generation value for the second matrix: "))
high_2 = int(input("Please input the maximum generation value for the second matrix: "))
value_type = str(input("Please input the type of values desired: "))

#Imports
from functions import generate_matrix_num
from functions import matrixes_add

#Functions
matrix_1 = generate_matrix_num(rows, cols, low_1, high_1, value_type)
matrix_2 = generate_matrix_num(rows, cols, low_2, high_2, value_type)
matrix_3 = matrixes_add(matrix_1, matrix_2)

#Outputs
print(f"Matrix 1: {matrix_1}")
print(f"Matrix 2: {matrix_2}")
print(f"Matrix 3: {matrix_3}")
