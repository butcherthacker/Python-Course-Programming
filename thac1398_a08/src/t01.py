"""
------------------------------------------------------------------------
[Accesses BST_linked.py to test linked BST methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""

#Imports
from BST_linked import BST

def plus_one(value):
    """
    ---------------------------------------------------------
    Adds one to a given integer value.
    Use: values = source.apply(func)
    -------------------------------------------------------
    Parameters:
        value - an integer (int)
    Returns:
        new_value
    ----------------------------------------------------------
    """
    new_value = value + 1
    
    return new_value


print("Testing for errors with an empty BST:")
empty_bst = BST()
empty_bst.insert(None)
print(empty_bst.is_balanced())
print(empty_bst.is_valid())
min_value = empty_bst.min()
print(min_value)
count = empty_bst.leaf_count()
print(count)
count = empty_bst.two_child_count()
print(count)
count = empty_bst.one_child_count()
print(count)
a = empty_bst.inorder()
print(a)
a = empty_bst.preorder()
print(a)
a = empty_bst.postorder()
values = empty_bst.levelorder()
print(values)

print()
print("Testing method eq:")
test_bst = BST()
test_bst.insert(0)
test_bst2 = BST()
test_bst2.insert(0)
equals = test_bst == test_bst2
print(equals)


bst = BST()
bst.insert(5)
bst.insert(3)
bst.insert(1)
bst.insert(7)
bst.insert(9)

print()
print("Testing BST update.")
updated = bst.update_r(5, plus_one)
print(updated)

print()
print("Printing BST contents.")
for item in bst:
    print(str(item))

print()
print("Testing if BST is balanced.")
b = bst.is_balanced()
print(b)

print()
print("Testing if BST is valid.")
b = bst.is_valid()
print(b)

print()
print("Testing BST count.")
number = bst.count()
print(number)

print()
print("Testing BST retrieve.")
v = bst.retrieve_r(5)
print(v)

print()
print("Testing BST minimum.")
min_value = bst.min_r()
print(min_value)

print()
print("Testing BST maximum.")
max_value = bst.max_r()
print(max_value)

print()
print("Testing BST leaf count.")
count = bst.leaf_count()
print(count)

print()
print("Testing BST one child count.")
count = bst.one_child_count()
print(count)

print()
print("Testing BST two child count.")
count = bst.two_child_count()
print(count)

print()
print("Testing if BST is in order.")
a = bst.inorder()

print()
print("Testing BST preorder.")
a = bst.preorder()
print(a)

print()
print("Testing BST postorder.")
a = bst.postorder()
print(a)

print()
print("Testing BST levelorder.")
values = bst.levelorder()
print(values)

print()
print("Testing BST remove.")
value = bst.remove(1)
print(value)
value = bst.remove(3)
print(value)

print()
print("Printing new BST contents.")
for item in bst:
    print(str(item))
    
print()
print("Testing if BST is balanced.")
b = bst.is_balanced()
print(b)