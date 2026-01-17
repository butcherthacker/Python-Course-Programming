"""
------------------------------------------------------------------------
[Program description here.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-12"
------------------------------------------------------------------------
"""

#Imports
from BST_linked import BST



print("Testing for errors with an empty BST:")
empty_bst = BST()
b = 0 in empty_bst
print(f"Is '0' in the BST: {b}")
zero, one, two = empty_bst.node_counts()
print(f"Number of nodes with zero children: {zero}")
print(f"Number of nodes with one children: {one}")
print(f"Number of nodes with two children: {two}")

bst = BST()
bst.insert(5)
bst.insert(3)
bst.insert(1)
bst.insert(7)
bst.insert(9)

print()
print("Printing BST contents.")
for item in bst:
    print(str(item))


print()
print("Testing method node_counts:")
zero, one, two = bst.node_counts()
print(f"Number of nodes with zero children: {zero}")
print(f"Number of nodes with one children: {one}")
print(f"Number of nodes with two children: {two}")


print()
print("Testing method parent for '1'")
b = bst.parent(1)
print(b)


print()
print("Testing method parent_r for '1'")
b = bst.parent_r(1)
print(b)