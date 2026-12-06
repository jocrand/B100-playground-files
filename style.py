# Fix the following:
# imports on separate lines
# uppercase snake for constants
# lowercase snake for variables
# two blank lines around class definition
# one blank line around function definition
# spacing inside parentheses
# spacing around operators, commas
# return not followed by parentheses


import sys
import os

MAX_RETRIES = 3


class user_account:
    """"""
    def __init__(self, user_name, is_active=True):
        self.user_name = user_name
        self.is_active = is_active

    def check_status(self):
        if self.is_active == True:
            return "Active"
        else:
            return "Inactive"


####################################################

# Write a function to check whether an input is numerical.
# Use a try-except to try to convert the input to an int, 
# and if that doesn't work, try to convert the input to a float

def is_numerical(input_num):
    """The function returns a message saying if the input_num is numerical."""
    # numerical = False
    try:
        value = int(input_num)
        # numerical = True
        return "The input is numerical"
    except:
        try:
            value = float(input_num)
            return "The input is numerical"
        except:
            return "Input not numerical"
    # return numerical

# calling the function:
# print(is_numerical("Happy Birthday"))
# print(is_numerical(3.14))
# print(is_numerical('5'))

# user_input = input("Enter a number: ")
# print(is_numerical(user_input))

#####################################################

# Define a function that accepts a filename and a word,
# then checks whether the file contains that word.
# Can you implement a try-except inside the function?
# You may assume the file is located in the same directory as the py script.

def check_file(fname, input_str):
    """The function searches fname for input_str, returns True if found."""
    with open(fname, 'r') as f:
        file_lines = f.readlines()
    print(file_lines)
    for line in file_lines:
        if input_str in line:
            return True
    return False

print(check_file("test_file.txt", "Wednesday"))




def main():




if __name__ == "__main__":
    main()



# # a related group
# def func1(x,y):
#     print('hi')

# def func2(u,v,w):
#     print('hello')
#     x = 5   # x is set to value 5


# # another related group
# def func3()    









