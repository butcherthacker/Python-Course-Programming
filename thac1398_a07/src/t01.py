"""
------------------------------------------------------------------------
[Accesses List_linked.py and Sorted_List_linked.py to test list methods with food.txt items.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-03-09"
------------------------------------------------------------------------
"""

#Imports
from List_linked import List
from Sorted_List_linked import Sorted_List
from Food_utilities import read_foods
from Food import Food


#Functions
file_handle = open("foods.txt", "r", encoding="utf-8")


foods = read_foods(file_handle)

print("Testing methods for unsorted linked list:")
print()

food_list = List()
for food in foods:
    food_list.append(food)

print("Testing for errors with an empty list:")
empty_list1 = List()
empty_list2 = List()
empty_list3 = List()
empty_list1.append(None)
empty_list1.clean()
empty_new_list = empty_list1.copy()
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
    
print()
print("Testing cleaning food list.")
list0 = List()
list0.append(foods[0])
list0.append(foods[1])
list0.append(foods[3])
list0.append(foods[3])
list0.append(foods[3])
list0.append(foods[3])
list0.append(foods[1])
list0.append(foods[3])
list0.clean_r()
print("The new food list after cleaning is:")
for food in list0:
    print(str(food))

print()
print("Testing copying food list.")
new_list = list0.copy()
print("The new food list after copying is:")
for food in new_list:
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

print("-------------------------------------------------------------------------------------------------------")

print("Testing methods for sorted linked list:")
print()

sorted_food_list = Sorted_List()
for food in foods:
    sorted_food_list.insert(food)


print("Testing for errors with an empty list:")
sorted_empty_list1 = Sorted_List()
sorted_empty_list2 = Sorted_List()
sorted_empty_list3 = Sorted_List()
sorted_empty_list1.insert(None)
sorted_empty_list1.clean()
sorted_empty_list3.combine(sorted_empty_list1, sorted_empty_list2)
sorted_empty_list3.intersection(sorted_empty_list1, sorted_empty_list2)
sorted_empty_list1.remove_many(None)


print()
print("Testing method getitem:")
get_item = sorted_food_list[0]
print(get_item)

print()
print("Testing method eq:")
sorted_test_list = Sorted_List()
sorted_test_list.insert(foods[0])
sorted_test_list2 = Sorted_List()
sorted_test_list2.insert(foods[0])
equals = sorted_test_list == sorted_test_list2
print(equals)
    
(print)
print("Testing cleaning food list.")
sorted_list0 = Sorted_List()
sorted_list0.insert(foods[0])
sorted_list0.insert(foods[1])
sorted_list0.insert(foods[3])
sorted_list0.insert(foods[3])
sorted_list0.insert(foods[3])
sorted_list0.insert(foods[3])
sorted_list0.clean()
print("The new food list after cleaning is:")
for food in sorted_list0:
    print(str(food))
    
print()
print("Counting the number of times item 1 appears in the list")
sorted_list1 = Sorted_List()
sorted_list1.insert(foods[0])
sorted_list1.insert(foods[0])
sorted_list1.insert(foods[0])
sorted_list1.insert(foods[0])
list_count = sorted_list1.count(foods[0])
print(f"Item 1 appears in the list {list_count} times.")


print()
print("Testing finding food object 3 in list.")
sorted_list2 = Sorted_List()
sorted_list2.insert(foods[0])
sorted_list2.insert(foods[1])
sorted_list2.insert(foods[2])
sorted_list2.insert(foods[3])
sorted_list2.insert(foods[4])
sorted_list2.insert(foods[5])
found = sorted_list2.find(foods[3])
print(f"""Food object 3 was found:
{found}""")
print()
print("Testing finding food object 6 in list.")
found = sorted_list2.find(foods[6])
print(f"""Food object 6 was found:
{found}""")

print()
print("Testing finding food object 1 index.")
sorted_list2.insert(foods[0])
index = sorted_list2.index(foods[0])
print(f"""Food object 1 was found:
{index}""")
print()
print("Testing finding food object 6 in list.")
index = sorted_list2.index(foods[6])
print(f"""Food object 6 was found:
{index}""")

print()
print("Testing combining two food lists.")
sorted_list1 = Sorted_List()
sorted_list1.insert(foods[0])
sorted_list2 = Sorted_List()
sorted_list2.insert(foods[1])

sorted_target = Sorted_List()

sorted_target.combine(list1, list2)
print("The combined list of food items 1 and 2 is:")
for food in sorted_target:
    print(str(food))

sorted_list3 = Sorted_List()
sorted_list3.insert(foods[0])
sorted_list3.insert(foods[1])
sorted_list3.insert(foods[3])
sorted_list3.insert(foods[7])
sorted_list3.insert(foods[11])
    
print()
print("Testing list max.")
list_max = sorted_list3.max()
print("Here is the max from the list:")
print(list_max)


print()
print("Testing list min.")
list_min = sorted_list3.min()
print("Here is the min from the list:")
print(list_min)


print()
print("Testing list peek.")
list_peek = sorted_list3.peek()
print("Here is the first food item in the sorted list:")
print(list_peek)

print()
print("Testing intersection of two food lists.")
sorted_list4 = Sorted_List()
sorted_list4.insert(foods[1])
sorted_target2 = Sorted_List()
sorted_target2.intersection(list3, list4)

print("The the intersection of the two food lists is:")
for food in sorted_target2:
    print(str(food))

print()
print("Testing list remove front.")
front_remove = sorted_list3.remove_front()
print("Here is the food item removed from the front:")
print(front_remove)


sorted_list4 = Sorted_List()
sorted_list4.insert(foods[0])
sorted_list4.insert(foods[1])
sorted_list4.insert(foods[3])
sorted_list4.insert(foods[3])
sorted_list4.insert(foods[3])
sorted_list4.insert(foods[3])

print()
print("Testing list remove many.")
sorted_list4.remove_many(food_list[3])
print("The new food list after remove many.")
for food in sorted_list4:
    print(str(food))
    
    
sorted_list5 = Sorted_List()
sorted_list5.insert(11)
sorted_list5.insert(22)
sorted_list5.insert(33)
sorted_list5.insert(44)
sorted_list5.insert(55)
sorted_list5.insert(66)
print()
mid = sorted_list5._count // 2 + sorted_list5._count % 2
print(mid)
mid_value = sorted_list5[mid - 1]
print(mid_value)
print("Testing list split.")
target1, target2 = sorted_list5.split()
print("First food list after splitting.")
for food in target1:
    print(str(food))
print()
print("Second food list after splitting.")
for food in target2:
    print(str(food))