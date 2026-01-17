"""
------------------------------------------------------------------------
[Accesses Priority_Queue_linked.py to test its priority queue methods.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-02-16"
------------------------------------------------------------------------
"""
#Imports
from Sorted_List_array import Sorted_List
from Food_utilities import read_foods

#Functions
file_handle = open("foods.txt", "r", encoding="utf-8")


foods = read_foods(file_handle)
food_list = Sorted_List()
for food in foods:
    food_list.insert(food)


print("Testing for errors with an empty list:")
empty_list1 = Sorted_List()
empty_list2 = Sorted_List()
empty_list3 = Sorted_List()
empty_list1.clean()
empty_list1.count(None)
empty_list1.find(None)
empty_list1.index(None)
empty_list3.intersection(empty_list1, empty_list2)
empty_list1.max()
empty_list1.min()
empty_list1.peek()
empty_list1.remove(None)
empty_list1.remove_front()
empty_list1.remove_many(None)
empty_list5, empty_list6 = empty_list1.split()
empty_list5, empty_list6 = empty_list1.split_alt()
empty_list5, empty_list6 = empty_list1.split_key(None)
empty_list3.union(empty_list1, empty_list2)


print("Testing method contains:")
get_item = food_list[0]
print(get_item)

print()
print("Testing method getitem:")
get_item = food_list[0]
print(get_item)

print()
print("Testing method eq:")
test_list = Sorted_List()
test_list.insert(foods[0])
test_list2 = Sorted_List()
test_list2.insert(foods[0])
equals = test_list == test_list2
print(equals)


print()
print("Testing cleaning food list.")
list0 = Sorted_List()
list0.insert(foods[0])
list0.insert(foods[1])
list0.insert(foods[3])
list0.insert(foods[3])
list0.insert(foods[3])
list0.insert(foods[3])
list0.clean()
print("The new food list after cleaning is:")
for food in list0:
    print(str(food))

print()
print("Counting the number of times item 1 appears in the list")
list1 = Sorted_List()
list1.insert(foods[0])
list1.insert(foods[0])
list1.insert(foods[0])
list1.insert(foods[0])
list_count = list1.count(foods[0])
print(f"Item 1 appears in the list {list_count} times.")


print()
print("Testing finding food object 3 in list.")
list2 = Sorted_List()
list2.insert(foods[0])
list2.insert(foods[1])
list2.insert(foods[2])
list2.insert(foods[3])
list2.insert(foods[4])
list2.insert(foods[5])
found = list2.find(foods[3])
print(f"""Food object 3 was found:
{found}""")
print()
print("Testing finding food object 6 in list.")
found = list2.find(foods[6])
print(f"""Food object 6 was found:
{found}""")

print()
print("Testing finding food object 1 index.")
list2.insert(foods[0])
index = list2.index(foods[0])
print(f"""Food object 1 was found:
{index}""")
print()
print("Testing finding food object 6 in list.")
index = list2.index(foods[6])
print(f"""Food object 6 was found:
{index}""")

print()
print("Testing intersection of two sorted food lists.")
list3 = Sorted_List()
list3.insert(foods[0])
list3.insert(foods[1])
list3.insert(foods[3])
list4 = Sorted_List()
list4.insert(foods[1])
target2 = Sorted_List()
target2.intersection(list3, list4)

print("The the intersection of the two food lists is:")
for food in target2:
    print(str(food))


print()
print("Testing list max.")
list_max = list3.max()
print("Here is the max from the list:")
print(list_max)


print()
print("Testing list min.")
list_min = list3.min()
print("Here is the min from the list:")
print(list_min)


print()
print("Testing list peek.")
list_peek = list3.peek()
print("Here is the first food item in the sorted list:")
print(list_peek)


print()
print("Testing list remove.")
list_remove = list3.remove(foods[3])
print("Here is the food item removed from the sorted list:")
print(list_remove)


print()
print("Testing list remove front.")
front_remove = list3.remove_front()
print("Here is the food item removed from the front:")
print(front_remove)


list4 = Sorted_List()
list4.insert(foods[0])
list4.insert(foods[1])
list4.insert(foods[3])
list4.insert(foods[3])
list4.insert(foods[3])
list4.insert(foods[3])

print()
print("Testing list remove many.")
list4.remove_many(foods[3])
print("The new food list after remove many.")
for food in list4:
    print(str(food))

print()
print("Testing list split.")
list5 = Sorted_List()
list5.insert(foods[0])
list5.insert(foods[1])
list5.insert(foods[2])
list5.insert(foods[4])
list5.insert(foods[5])
list5.insert(foods[6])
print("List prior to splitting:")
for food in list5:
    print(str(food))

print()
list6, list7 = list5.split()
print("First list after splitting:")
for food in list6:
    print(str(food))

print()
print("Second list after splitting:")
for food in list7:
    print(str(food))


print()
print("Testing list split key with item 2.")
list11 = Sorted_List()
list11.insert(foods[0])
list11.insert(foods[1])
list11.insert(foods[2])
list11.insert(foods[4])
list11.insert(foods[5])
list11.insert(foods[6])

list12, list13 = list11.split_key(foods[4])
print("First list after key splitting:")
for food in list12:
    print(str(food))
    
print()
print("Second list after key splitting:")
for food in list13:
    print(str(food))


print()
print("Testing list split alt.")
list8 = Sorted_List()
list8.insert(foods[0])
list8.insert(foods[1])
list8.insert(foods[2])
list8.insert(foods[4])
list8.insert(foods[5])
list8.insert(foods[6])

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