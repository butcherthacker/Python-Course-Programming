"""
------------------------------------------------------------------------
[Data structures utilities functions.]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-12"
------------------------------------------------------------------------
"""
#Imports
from Stack_array import Stack
from Queue_array import Queue
from Priority_Queue_array import Priority_Queue
from List_array import List

def array_to_stack(stack, source):
    """
    -------------------------------------------------------
    Pushes contents of source onto stack. At finish, source is empty.
    Last value in source is at bottom of stack,
    first value in source is on top of stack.
    Use: array_to_stack(stack, source)
    -------------------------------------------------------
    Parameters:
        stack - a Stack object (Stack)
        source - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    while len(source) !=0:
        stack.push(source.pop(-1))
    
    return
    
    
def stack_to_array(stack, target):
    """
    -------------------------------------------------------
    Pops contents of stack into target. At finish, stack is empty.
    Top value of stack is at end of target,
    bottom value of stack is at beginning of target.
    Use: stack_to_array(stack, target)
    -------------------------------------------------------
    Parameters:
        stack - a Stack object (Stack)
        target - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    
    while not stack.is_empty():
        target.insert(0, stack.pop())
        
    return
    
    
def stack_test(source):
    """
    -------------------------------------------------------
    Tests the methods of Stack for empty and
    non-empty stacks using the data in source:
    is_empty, push, pop, peek
    (Testing pop and peek while empty throws exceptions)
    Use: stack_test(source)
    -------------------------------------------------------
    Parameters:
        source - list of data (list of ?)
    Returns:
        None
    -------------------------------------------------------
    """
    
    stack = Stack()
    for value in source:
        stack.push(value)
    if stack.is_empty():
        print("The stack is empty.")
    else:
        print("The stack is not empty.")
        value_1 = stack.peek()
        print(f"'{value_1}' is the first item in the stack.")
        value_2 = stack.pop()
        print(f"'{value_2}' has been popped off the stack.")
        value_3 = stack.peek()
        print(f"'{value_3}' is now the first item in the stack.")
        
    return


def array_to_queue(queue, source):
    """
    -------------------------------------------------------
    Inserts contents of source into queue. At finish, source is empty.
    Last value in source is at rear of queue,
    first value in source is at front of queue.
    Use: array_to_queue(queue, source)
    -------------------------------------------------------
    Parameters:
        queue - a Queue object (Queue)
        source - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    
    while len(source) > 0:
        queue.insert(source.pop(0))
        
    return

def queue_to_array(queue, target):
    """
    -------------------------------------------------------
    Removes contents of queue into target. At finish, queue is empty.
    Front value of queue is at front of target,
    rear value of queue is at end of target.
    Use: queue_to_array(queue, target)
    -------------------------------------------------------
    Parameters:
        queue - a Queue object (Queue)
        target - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    while queue.is_empty() != True:
        target.append(queue.remove())
        
    return

def queue_test(a):
    """
    -------------------------------------------------------
    Tests queue implementation.
  Tests the methods of Queue are tested for both empty and
  non-empty queues using the data in a:
        is_empty, insert, remove, peek, len
    Use: queue_test(a)
    -------------------------------------------------------
    Parameters:
        a - list of data (list of ?)
    Returns:
        None
    -------------------------------------------------------
    """
    queue = Queue()
    
    for value in a:
        queue.insert(value)
    if queue.is_empty():
        print("The queue is empty.")
    else:
        print("The queue is not empty.")
        queue_len = len(queue)
        print(f"The queue is currently {queue_len} items long.")
        value_1 = queue.peek()
        print(f"'{value_1}' is the first item in the queue.")
        value_2 = queue.remove()
        print(f"'{value_2}' has been removed from the queue.")
        value_3 = queue.peek()
        print(f"'{value_3}' is now the first item in the queue.")
        
    print(f"Here are the full contents of the queue:")
    for item in queue:
        print(item)
        

    return


def array_to_pq(pq, source):
    """
    -------------------------------------------------------
    Inserts contents of source into pq. At finish, source is empty.
    Last value in source is at rear of pq,
    first value in source is at front of pq.
    Use: array_to_pq(pq, source)
    -------------------------------------------------------
    Parameters:
        pq - a Priority_Queue object (Priority_Queue)
        source - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    while len(source) > 0:
        pq.insert(source.pop(0))

    return


def pq_to_array(pq, target):
    """
    -------------------------------------------------------
    Removes contents of pq into target. At finish, pq is empty.
    Highest priority value in pq is at front of target,
    lowest priority value in pq is at end of target.
    Use: pq_to_array(pq, target)
    -------------------------------------------------------
    Parameters:
        pq - a Priority_Queue object (Priority_Queue)
        target - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    while pq.is_empty() != True:
        target.append(pq.remove())
        
    return

def priority_queue_test(a):
    """
    -------------------------------------------------------
    Tests priority queue implementation.
    Test the methods of Priority_Queue are tested for both empty and
    non-empty priority queues using the data in a:
        is_empty, insert, remove, peek
    Use: priority_queue_test(a)
    -------------------------------------------------------
    Parameters:
        a - list of data (list of ?)
    Returns:
        None
    -------------------------------------------------------
    """
    pq = Priority_Queue()

    # tests for the priority queue methods go here
    # print the results of the method calls and verify by hand
    for value in a:
        pq.insert(value)
    if pq.is_empty():
        print("The queue is empty.")
    else:
        print("The queue is not empty.")
        value_1 = pq.peek()
        print(f"'{value_1}' is the highest priority item in the queue.")
        value_2 = pq.remove()
        print(f"'{value_2}' has been removed from the queue.")
        value_3 = pq.peek()
        print(f"'{value_3}' is now the highest priority in the queue.")
        
    print(f"Here are the full contents of the queue:")
    for item in pq:
        print(item)
        

    return

def array_to_list(llist, source):
    """
    -------------------------------------------------------
    Appends contests of source to llist. At finish, source is empty.
    Last element in source is at rear of llist,
    first element in source is at front of llist.
    Use: array_to_list(llist, source)
    -------------------------------------------------------
    Parameters:
        llist - a List object (List)
        source - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    while len(source) > 0:
        llist.append(source.pop(0))
    
    return

def list_to_array(llist, target):
    """
    -------------------------------------------------------
    Removes contents of llist into target. At finish, llist is empty.
    Front element of llist is at front of target,
    rear element of llist is at rear of target.
    Use: list_to_array(llist, target)
    -------------------------------------------------------
    Parameters:
        llist - a List object (List)
        target - a Python list (list)
    Returns:
        None
    -------------------------------------------------------
    """
    while llist.is_empty() != True:
        target.append(llist.pop(0))
        
    return
    
def list_test(source):
    """
    -------------------------------------------------------
    Tests List implementation.
    The methods of List are tested for both empty and
    non-empty lists using the data in source
    Use: list_test(source)
    -------------------------------------------------------
    Parameters:
        source - list of data (list of ?)
    Returns:
        None
    -------------------------------------------------------
    """
    lst = List()
    
    for value in source:
        lst.append(value)
        
    
    if lst.is_empty():
        print("The list is empty.")
        list_len = len(lst)
        print(f"The list is currently {list_len} items long.")
        print(f"Here are the full contents of the list currently:")
        for item in lst:
            print(item)
        print()
    else:
        print("The list is not empty.")
        list_len = len(lst)
        print(f"The list is currently {list_len} items long.")
        lst.insert(0, source[1])
        print(f"""The following has been copied and inserted to the start of the list:
        
{source[1]}""")
        print()
        value_2 = lst.remove(source[0])
        print(f"""The following item has been removed from the list:
        
{value_2}""")
        print()
        lst.append(source[0])
        print(f"""The following has been copied and appended to the end of the list:
        
{source[0]}""")
        print()
        value_4 = lst.max()
        print(f"""The maximum value in the list is:
        
{value_4}""")
        print()
        value_5 = lst.min()
        print(f"""The minimum value in the list is:
        
{value_5}""")
        print()
        print(f"Here are the full contents of the list currently:")
        
        search_index = lst.find(source[3])
        print(f"""Here is the item in the list at position 4:

{search_index}""")
        print()
        
        index = lst.index(source[4])
        print(f"""The item:

{source[4]}

is located at index {index}""")
        print()
        
        count = lst.count(source[1])
        print(f"The second item in the list occurs {count} times.")
        
        print()
        for item in lst:
            print(item)
        
    return
    
    lst = List()
    
    if lst.is_empty():
        print("The list is empty.")
        
        for data in source:
            lst.append(data)
        print(f"Appended data to the end of the list.")
    
    
    else:
        print("The list is not empty.")
        """for data in source:
            print(f"The maximum value is: {lst.max()}")
            print(f"The minimum value is: {lst.min()}")
            print(f"Number of 1's in list: {lst.count(1)}")
            print(f"Index of number 1 in list: {lst.index(1)}")
            print(f"Find number 1 in list: {lst.find(1)}")
            print(f"Removing number 1 from list{lst.remove(1)}")"""
    
            
            

    return

    lst = List()
    
    for value in source:
        list.append(value)
    if lst.is_empty():
        print("The list is empty.")
    else:
        print("The list is not empty.")
        list_len = len(lst)
        print(f"The queue is currently {list_len} items long.")
        value_1 = lst.peek()
        print(f"'{value_1}' is the first item in the list.")
        value_2 = lst.remove()
        print(f"'{value_2}' has been removed from the list.")
        value_3 = lst.peek()
        print(f"'{value_3}' is now the first item in the list.")
        value_4 = lst.max()
        print(f"The maximum value in the list is: {value_4}")
        value_5 = lst.min()
        print(f"The minimum value in the list is: {value_5}")
        
    print(f"Here are the full contents of the list:")
    for item in lst:
        print(item)
        

    return