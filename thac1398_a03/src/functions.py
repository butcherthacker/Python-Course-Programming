"""
------------------------------------------------------------------------
[Library of functions to be called upon by each task file]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-27"
------------------------------------------------------------------------
"""
# Imports
from Stack_array import Stack
from utilities import array_to_stack
from utilities import stack_to_array

# Constants
OPERATORS = "+-*/"

def stack_combine(source1, source2):
    """
    -------------------------------------------------------
    Combines two source stacks into a target stack.
    When finished, the contents of source1 and source2 are interlaced
    into target and source1 and source2 are empty.
    Use: target = stack_combine(source1, source2)
    -------------------------------------------------------
    Parameters:
        source1 - a stack (Stack)
        source2 - another stack (Stack)
    Returns:
        target - the contents of the source1 and source2
            are interlaced into target (Stack)
    -------------------------------------------------------
    """
    target = Stack()
    
    while not source1.is_empty() or not source2.is_empty():
        
        if not source1.is_empty():
            target.push(source1.pop())
            
        if not source2.is_empty():
            target.push(source2.pop())
            
    return target
    
    
def stack_reverse(source):
    """
    -------------------------------------------------------
    Reverses the contents of a stack.
    Use: stack_reverse(source)
    -------------------------------------------------------
    Parameters:
        source - a Stack (Stack)
    Returns:
        None
    -------------------------------------------------------
    """
    array = []
    
    stack_to_array(source, array)
    
    array_to_stack(source, array)
    
    return
    
    
def is_palindrome_stack(string):
    """
    -------------------------------------------------------
    Determines if string is a palindrome. Ignores case, digits, spaces, and
    punctuation in string.
    Use: palindrome = is_palindrome_stack(string)
    -------------------------------------------------------
    Parameters:
        string - a string (str)
    Returns:
        palindrome - True if string is a palindrome, False otherwise (bool)
    -------------------------------------------------------
    """
    string = string.upper()
    string2 = ""
    
    
    stack = Stack()
    palindrome = True
    
    n = len(string)
    i = 0
    
    while i < n:
        if string[i].isalpha():
            stack.push(string[i])
            string2 = string2 + string[i]
            
        i = i + 1      
        
    n = len(string2)
    i = 0
    
    while i < n:
        if not stack.pop() == string2[i]:
            palindrome = False
            
        i = i + 1
        
    return palindrome
    
    
def postfix(string):
    """
    -------------------------------------------------------
    Evaluates a postfix expression.
    Use: answer = postfix(string)
    -------------------------------------------------------
    Parameters:
        string - the postfix string to evaluate (str)
    Returns:
        answer - the result of evaluating string (float)
    -------------------------------------------------------
    """
    
    stack = Stack()
    characters = string.split()
    
    for character in characters:
        if character not in OPERATORS:
            stack.push(character)
        else:
            first = float(stack.pop())
            second = float(stack.pop())
            if character == "+":
                stack.push(second + first)
            elif character == "-":
                stack.push(second - first)
            elif character == "*":
                stack.push(second * first)
            else:
                stack.push(second / first)
    
    answer = stack.pop()
    
    return answer
    
    
    
def stack_maze(maze):
    """
    -------------------------------------------------------
    Solves a maze using Depth-First search.
    Use: path = stack_maze(maze)
    -------------------------------------------------------
    Parameters:
        maze - dictionary of points in a maze, where each point
            represents a corridor end or a branch. Dictionary
            keys are the name of the point followed by a list of
            branches, if any. First point is named 'Start', exit
            is named 'X' (dict)
    Returns:
        path - list of points visited before the exit is reached,
            does not include 'Start', but does include 'X'.
            Return None if there is no exit (list of str)
    -------------------------------------------------------
    """
    
    stack = Stack()
    
    stack.push('Start')
    path = []
    checked = ['Start']
    location = stack.peek()
    branches = maze[location]
    
    if "X" in branches:
        path.append("X")
    
    while "X" not in branches and not stack.is_empty():
        branches = maze[location]
        
        for i in branches:
            if i not in checked:
                stack.push(i)
        
        if "X" in branches:
            path.append("X")
        else: 
            location = stack.pop()

        if location not in checked:
            checked.append(location)
            path.append(location)
            
    if "X" not in path:
        path = None
            
    return path
            
            