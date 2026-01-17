"""
------------------------------------------------------------------------
[Calls upon a function to solve mazes using a Depth-First search.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
# Imports
from functions import stack_maze

#Functions
maze1 = {'Start': ['A'], 'A': ['B', 'C'], 'B': [], 'C': ['D', 'E'],
        'D': [], 'E': ['F', 'X'], 'F': ['G', 'H'], 'G': [], 'H': []}
path1 = stack_maze(maze1)


maze2 = {'Start': ['A'], 'A':['B', 'C'], 'B':[], 'C':['D', 'E'],
    'D':[], 'E': ['X', 'F'], 'F':['G'], 'G':['C']}
path2 = stack_maze(maze2)


maze3 = {'Start': ['A'], 'A':[]}
path3 = stack_maze(maze3)


maze4 = {'Start': ['X']}
path4 = stack_maze(maze4)


maze5 = {'Start': ['A'], 'A': ['B', 'C'], 'B': [], 'C': ['D', 'E'],
        'D': [], 'E': ['F', 'J'], 'J':[], 'F': ['G', 'H'], 'G': [], 'H': []}
path5 = stack_maze(maze5)


maze6 = {'Start': ['A'], 'A': ['B', 'C'], 'B': [], 'C': ['D', 'E'],
        'D': [], 'E': ['F', 'J'], 'J':[], 'F': ['G', 'H'], 'G': [], 'H': [], 'X':[]}
path6 = stack_maze(maze6)


#Outputs
print(f"Solution to maze 1: {path1}")
print(f"Solution to maze 2: {path2}")
print(f"Solution to maze 3: {path3}")
print(f"Solution to maze 4: {path4}")
print(f"Solution to maze 5: {path5}")
print(f"Solution to maze 6: {path6}")