"""
------------------------------------------------------------------------
[Calls upon a function to test comparison totals using an array-based list Hash_Set.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""

#Imports
from functions import insert_words
from functions import comparison_total
from Hash_Set_array import Hash_Set

#Functions
file_handle = open('otoos610.txt', 'r')
hash_set = Hash_Set(20)

insert_words(file_handle, hash_set)
total, max_word = comparison_total(hash_set)

#Outputs
print("Using array-based list Hash_Set")
print()

print(f"Total Comparisons: {total:,}")
print(f"Word with maximum comparisons: '{max_word.word}' : {max_word.comparisons:,}")