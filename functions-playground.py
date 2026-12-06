# import math    # this is importing the python math module
#                 # now any things defined inside the math module can be called <module name>.<function name>()
# my_num = math.sqrt(16)    # sqrt() is a FUNCTION defined inside math module
# print(my_num)

# print(math.pi)          # pi is a VALUE defined inside the math module


# # # or we can import just the part of the module we want to use
# from math import sqrt
# my_num = sqrt(16)       # notice doing it this way we don't have to write math.sqrt()
# print(my_num)


# the python interpreter can access the docstring of our function
# def my_func():
#     """this function is awesome"""
#     return 0

# print(my_func.__doc__)   # two underscores on each side of doc


### taking input paramenters
# def upper_char(input_char):       # the func expects exactly one argument
#     """this func takes a character and returns its upper case"""
#     return input_char, input_char.upper()

# result1, result2 = upper_char('b')
# print(result1, result2)


# def concat_strs(x1, x2, x3):
#     """this func takes three strings and returns the concatenated str"""
#     return x1 + x2 + x3

# # print(concat_strs("a", "b"))     # produces an error because the func is expecting three arguments
# print(concat_strs("a", "b", "c")) 


# # DEFAULT parameter values
def my_func(x1=100, x2=50):
    """func accepts two ints and returns their sum.
    If no int args are provided, the defaults 100 and 50 will be used."""
    print(f"x1 is {x1} and x2 is {x2}")
    return x1 + x2

# print(my_func())     # sending zero args
# print(my_func(8))    # sending one arg - it will be used for the first (leftmost) available parameter
# print(my_func(8, 12))# sending both args

# def my_func(x1, x2=50, x3=11):   # all params to right of x2 must have defaults as well
#     return x1 + x2

# print(my_func(3, 4, 5))

# # NAMED arguments
# we state the param name that each arg is used for, and position doesn't matter
# def my_func(a, b, c):
#     """func accepts three args a, b, and c"""
#     return a + b + c

# print(my_func(a="bob", c="cat", b="hat"))


# # ARBITRARY number of arguments
def my_func(*args):
    """the func collects however many arguments are sent in into a single tuple"""
    print(type(args))
    # print(type(args[0]))
    # print(type(args[1]))
    return list(args)

result = my_func(15, 20)
print(result)


# LAMBDA functions 

# sq = lambda x: x * x
# print(sq(5))
# print(sq(6))

# nums = [1, 2, 3, 4]
# evens = filter(lambda x: x % 2 == 0, nums)     # use the python built-in func filter(<function>, <iterable>)
# print(list(evens))    # we transform the 'filter' object into a list so we can see its values


### SCOPE

# # x defined outside my_func
# x = 5

# # variable defined inside a function do not overwrite variables defined outside a func
# def my_func():
#     x = 7
#     print(f"inside x is {x}")

# print(f"outside x is {x}")
# my_func()
# print(f"outside x is {x}")


# # x defined outside my_func
# x = 5

# def my_func():
#     global x    # this says we are operating on the x defined globally, outside this func
#     x = 7
#     print(f"inside x is {x}")

# print(f"outside x is {x}")
# my_func()
# print(f"outside x is {x}")


# ### Type hinting
# # This tells the developer what data types are expected as inputs and output.

# def regular_func(x):
#     """The function accepts an integer and returns one more than the int."""
#     return_value = x * 2
#     return return_value

# def type_hint_func(x: int) -> int:
#     """The function accepts an integer and returns one more than the int."""
#     return_value = x * 2
#     return return_value

# # result = regular_func("5")
# # result = type_hint_func("5")
# # print(result)