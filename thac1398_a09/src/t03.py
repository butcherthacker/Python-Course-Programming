"""
------------------------------------------------------------------------
[Calls upon a function to test comparison totals using a linked BST Hash_Set.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""
# Imports
from functions import insert_words, comparison_total
from Hash_Set_BST import Hash_Set

#Functions
fv = open('otoos610.txt', 'r')
hash_set = Hash_Set(20)

insert_words(fv, hash_set)
total, max_word = comparison_total(hash_set)

#Outputs
print("Using linked BST Hash_Set")
print()

print(f"Total Comparisons: {total:,}")
print(f"Word with maximum comparisons: '{max_word.word}' : {max_word.comparisons:,}")