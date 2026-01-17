"""
------------------------------------------------------------------------
[Library of functions to be called upon by each task file]
------------------------------------------------------------------------
Author: Angus Thacker
ID: 169061398
Email: thac1398@mylaurier.ca
__updated__ = "2024-01-10"
------------------------------------------------------------------------
"""
# Imports
from random import randint
from random import uniform
from math import fabs

# Constants
VOWELS = "AEIOUaeiou"


def generate_integer_list(n, low, high):
    """
    -------------------------------------------------------
    Generates a list of random integers.
    Requires import: from random import randint
    Use: values = generate_integer_list(n, low, high)
    -------------------------------------------------------
    Parameters:
        n - number of values to generate (int, > 0)
        low - low value range (int)
        high - high value range (int, > low)
    Returns:
        values - a list of random integers (list of int)
    -------------------------------------------------------
    """

    values = []
    
    for i in range(n):
        values.insert(i, randint(low, high))

    return values


def generate_matrix_num(rows, cols, low, high, value_type):
    """
    -------------------------------------------------------
    Generates a 2D list of numbers of the given type, 'float' or 'int'.
    (To generate random float number use random.uniform and to
    generate random integer number use random.randint)
    Use: matrix = generate_matrix_num(rows, cols, low, high, value_type)
    -------------------------------------------------------
    Parameters:
        rows - number of rows in the list (int > 0)
        cols - number of columns (int > 0)
        low - low value of range (float)
        high - high value of range (float > low)
        value_type - type of values in the list, 'float' or 'int' (str)
    Returns:
        matrix - a 2D list of random numbers (2D list of float/int)
    -------------------------------------------------------
    """
    matrix = []
    i = 0
    
    while i < rows:
        row = []
        j = 0
        while j < cols:
            if value_type == "float":
                row.append(uniform(low, high))
            else:
                row.append(randint(low, high))
            
            j = j + 1
        matrix.append(row)
        i = i + 1
    
    return matrix


def clean_list(values):
    """
    -------------------------------------------------------
    Removes all duplicate values from a list: values contains
    only one copy of each of its integers. The order of values
    must be preserved.
    Use: clean_list(values)
    -------------------------------------------------------
    Parameters:
        values - a list of integers (list of int)
    Returns:
        None
    -------------------------------------------------------
    """
    i = 1
    n = len(values)

    while i < n:
        if values[i] in values[:i]:
            values.pop(i)
            n = len(values)
        else:
            i = i + 1

    return


def list_subtraction(minuend, subtrahend):
    """
    -------------------------------------------------------
    Alters the contents of minuend so that it does not contain
    any values in subtrahend.
    i.e. the values in the first list that appear in the second list
    are removed from the first list.
    Use: list_subtraction(minuend, subtrahend)
    -------------------------------------------------------
    Parameters:
        minuend - a list of values (list)
        subtrahend - a list of values to not include in difference (list)
    Returns:
        None
    ------------------------------------------------------
    """

    i = 0
    n = len(minuend)

    while i < n:
        if minuend[i] in subtrahend:
            minuend.pop(i)
            n = len(minuend)

        else:
            i = i + 1

    return


def dsmvwl(string):
    """
    -------------------------------------------------------
    Disemvowels a string. out contains all the characters in s
    that are not vowels. ('y' is not considered a vowel.) Case is preserved.
    Use: out = dsmvwl(string)
    -------------------------------------------------------
    Parameters:
       string - a string (str)
    Returns:
       out - string with the vowels removed (str)
    -------------------------------------------------------
    """


    i = 0
    n = len(string) - 1
    out = string

    while i < n:
        if out[i] in VOWELS:
            out = (out[:i] + out[i+1:])
            n = len(out)

        else:
            i = i + 1

    return out


def file_analyze(fv):
    """
    -------------------------------------------------------
    Analyzes the characters in a file.
    The contents of the file must be unchanged:
    Do not strip() the lines.
    Use: upp, low, dig, whi, rem = file_analyze(fv)
    -------------------------------------------------------
    Parameters:
        fv - an already open file reference (file variable)
    Returns:
        upp - the number of uppercase letters in the file (int)
        low - the number of lowercase letters in the file (int)
        dig - the number of digits in the file (int)
        whi - the number of whitespace characters in the file (int)
        rem - the number of remaining characters in the file (int)
    -------------------------------------------------------
    """

    upp = 0
    low = 0
    dig = 0
    whi = 0
    rem = 0
    line = fv.readline()

    while line != "":
        for i in range(len(line)):
            character = line[i]
            if character.strip().isupper():
                upp = upp + 1
            elif character.strip().islower():
                low = low + 1
            elif character.strip().isdigit():
                dig = dig + 1
            elif character.isspace():
                whi = whi + 1
            else:
                rem = rem + 1

        line = fv.readline()

    return upp, low, dig, whi, rem


def is_leap_year(year):
    """
    -------------------------------------------------------
    Leap year determination.
    Use: leap_year = is_leap_year(year)
    -------------------------------------------------------
    Parameters:
        year - year to determine if it is a leap year (int > 0)
    Returns:
        leap_year - True if year is a leap year, False otherwise (boolean)
    -------------------------------------------------------
    """

    if year % 400 == 0:
        result = True

    elif year % 100 == 0:
        result = False

    elif year % 4 == 0:
        result = True

    else:
        result = False

    return result


def is_valid(name):
    """
    -------------------------------------------------------
    Determines if name is a valid Python variable name.
    Variables names must start with a letter or an underscore.
    The rest of the variable name may consist of letters, numbers
    and underscores.
    Use: valid = is_valid(name)
    -------------------------------------------------------
    Parameters:
        name - a string to test as a Python variable name (str)
    Returns:
        valid - True if name is a valid Python variable name,
            False otherwise (boolean)
    -------------------------------------------------------
    """
    if name == '':
        valid = False
    
    elif name[0].isalpha() or name[0] == '_':
        valid = True

    else:
        valid = False

    i = 1
    n = len(name)

    while i < n and valid == True:
        if name[i].isalnum() or name[i] == '_':
            valid = True

        else:
            valid = False

        i = i + 1

    return valid


def max_diff(a):
    """
    -------------------------------------------------------
    Returns maximum absolute difference between adjacent values in a list.
    a must be unchanged.
    Use: md = max_diff(a)
    -------------------------------------------------------
    Parameters:
        a - a list of values (list of int)
    Returns:
        md - the largest absolute difference between adjacent
            values in a list (int)
    -------------------------------------------------------
    """
    md = 0
    i = 0
    n = len(a) - 1

    while i < n:
        if fabs(a[i]-a[i+1]) > md:
            md = int(fabs(a[i]-a[i+1]))

        i = i + 1

    return md
    
    


def matrix_stats(a):
    """
    -------------------------------------------------------
    Determines the smallest, largest, total, and average of
    the values in the 2D list a. You may assume there is at
    least one value in a.
    a must be unchanged.
    Use: small, large, total, average = matrix_stats(a):
    -------------------------------------------------------
    Parameters:
        a - a 2D list of numbers (2D list of float)
    Returns:
        small - the smallest number in a (float)
        large - the largest number in a (float)
        total - the total of all numbers in a (float)
        average - the average of all numbers in a (float)
    -------------------------------------------------------
    """
    if a == []:
        small = 0
        large = 0
    else:
        small = float('inf')
        large = float('-inf')
    total = 0
    average = 0
    count = 0
    
    
    for row in a:
        for i in row:
            if i < small:
                small = i
                    
            if i > large:
                large = i
                
            total += i
        
        count = len(a) * len(a[0])
        
    if count > 0:
        average = total / count
    
    return small, large, total, average


def matrixes_add(a, b):
    """
    -------------------------------------------------------
    Sums the contents of matrixes a and b. a and b must have
    the same number of rows and columns.
    a and b must be unchanged.
    Use: c = matrixes_add(a, b)
    -------------------------------------------------------
    Parameters:
        a - a 2D list (2D list of int/float)
        b - a 2D list (2D list of int/float)
    Returns:
        c - the a sum of a and b (2D list of int/float)
    -------------------------------------------------------
    """
    assert len(a) == len(b) and len(a[0]) == len(b[0])
    
    c = []
    
    for i in range(len(a)):
        row = []
        for j in range(len(a[0])):
            row.append(a[i][j]+b[i][j])
        c.append(row)
            
    return c
    
    
