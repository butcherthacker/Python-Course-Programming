"""
------------------------------------------------------------------------
[Calls upon a function to combine two separate stacks, interlacing them into a target stack.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
#Imports
from Stack_array import Stack
from functions import stack_combine
from utilities import array_to_stack



#Inputs
array1 = []
array2 = []
input1 = str(input("Please input the first array of values ('!' to stop): "))
while input1 != '!':
    array1.append(input1)
    input1 = str(input("Please input the first array of values ('!' to stop): "))
        
        
input2 = str(input("Please input the second array of values ('!' to stop): "))
while input2 != '!':
    array2.append(input2)
    input2 = str(input("Please input the second array of values ('!' to stop): "))


#Functions
source1 = Stack()
source2 = Stack()
array_to_stack(source1, array1)
array_to_stack(source2, array2)
target = stack_combine(source1, source2)


#Output
print(f"Here are the full contents of the combined stack:")
for item in target:
    print(item)