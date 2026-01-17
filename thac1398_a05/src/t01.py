"""
------------------------------------------------------------------------
[Accesses Queue_linked.py to test its queue methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-16"
------------------------------------------------------------------------
"""
#Imports
from List_array import List
from Food_utilities import read_foods
from Food import Food

#Functions
file_handle = open("foods.txt", "r", encoding="utf-8")


foods = read_foods(file_handle)
food_list = List()
for food in foods:
    food_list.append(food)

print("Testing for errors with an empty list:")
empty_list1 = List()
empty_list2 = List()
empty_list3 = List()
empty_list1.append(None)
empty_list1.clean()
empty_list3.combine(empty_list1, empty_list2)
empty_list3.intersection(empty_list1, empty_list2)
empty_list1.prepend(None)
empty_list1.remove_front()
empty_list1.remove_many(None)
empty_list5, empty_list6 = empty_list1.split()
empty_list5, empty_list6 = empty_list1.split_alt()
empty_list3.union(empty_list1, empty_list2)


print()
print("Testing method getitem:")
get_item = food_list[0]
print(get_item)

print()
print("Testing method eq:")
test_list = List()
test_list.append(foods[0])
test_list2 = List()
test_list2.append(foods[0])
equals = test_list == test_list2
print(equals)
    
(print)
print("Testing cleaning food list.")
list0 = List()
list0.append(foods[0])
list0.append(foods[1])
list0.append(foods[3])
list0.append(foods[3])
list0.append(foods[3])
list0.append(foods[3])
list0.clean()
print("The new food list after cleaning is:")
for food in list0:
    print(str(food))

print()
print("Testing combining two food lists.")
list1 = List()
list1.append(foods[0])
list2 = List()
list2.append(foods[1])

target = List()

target.combine(list1, list2)
print("The combined list of food items 1 and 2 is:")
for food in target:
    print(str(food))

print()
print("Testing intersection of two food lists.")
list3 = List()
list3.append(foods[0])
list3.append(foods[1])
list3.append(foods[3])
list4 = List()
list4.append(foods[1])
target2 = List()
target2.intersection(list3, list4)

print("The the intersection of the two food lists is:")
for food in target2:
    print(str(food))
    
print()
print("Testing prepend with food list.")
list3.prepend(Food("Alphagetti", 9, True, None))
print("The new food list after prepend is:")
for food in list3:
    print(str(food))

print()
print("Testing list remove front.")
front_remove = list3.remove_front()
print("Here is the food item removed from the front:")
print(front_remove)


list4 = List()
list4.append(foods[0])
list4.append(foods[1])
list4.append(foods[3])
list4.append(foods[3])
list4.append(foods[3])
list4.append(foods[3])

print()
print("Testing list remove many.")
list4.remove_many(food_list[3])
print("The new food list after remove many.")
for food in list4:
    print(str(food))

print()
print("Testing list split.")
list5 = List()
list5.append(foods[0])
list5.append(foods[1])
list5.append(foods[2])
list5.append(foods[4])
list5.append(foods[5])
list5.append(foods[6])

list6, list7 = list5.split()
print("First list after splitting:")
for food in list6:
    print(str(food))

print()
print("Second list after splitting:")
for food in list7:
    print(str(food))


print()
print("Testing list split alt.")
list8 = List()
list8.append(foods[0])
list8.append(foods[1])
list8.append(foods[2])
list8.append(foods[4])
list8.append(foods[5])
list8.append(foods[6])

list9, list10 = list8.split_alt()
print("First list after alt splitting:")
for food in list9:
    print(str(food))

print()
print("Second list after alt splitting:")
for food in list10:
    print(str(food))

print()
print("Testing list union after splitting.")

list8.union(list9, list10)
print("Combined list after union:")
for food in list8:
    print(str(food))
