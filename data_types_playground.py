# print(type(3))
# print(type('Helo'))    # USE ctrl + / to comment mult lines  OR to uncomment mult lines
# or use """    some comment lines """



# # multi-line string
# my_multi_line_str = """Well
# hello
# there"""
# print(my_multi_line_str)

my_str = "Hello " + "World"
# print(my_str)
# print(len(my_str))
# print(my_str[0])
# print(my_str[1])
# print(my_str[-1])
# print(my_str[0:-5])
# print(my_str[0:6])

# print((my_str + ' ') * 4)

# my_string = "Hello World!"
# print(my_string[2:5])

# cap_string = my_string.upper()
# print(cap_string)

# new_string = my_string.replace('o','i')
# print(new_string)

# print(my_string.split(' '))
# print(my_string.split('l'))

# print(my_string.find('e'))

# # Formatting strings
# print('The name is {}'.format('Jo'))

# user_name = 'Jo'
# print(f'The name is {user_name}')


# x = 5
# y = 5
# print(x is y)

# LISTS
# my_list = [1, 2, 3]
# print(my_list)
# my_list.append(16)
# print(my_list)

# # IMMUTABILITY OF STRINGS
# s = 'hi'
# s.replace('i', 'a')
# print(s)
# s = s.replace('i', 'a')
# print(s)

# TUPLES
# my_tuple = (1, 'hi', (4,2), [5,8])
# print(type(my_tuple[0]))
# print(type(my_tuple[1]))
# print(type(my_tuple[2]))
# print(type(my_tuple[3]))

# # SETS
# setA = {1, 2, 3, 3}
# print(setA)

# #setA.append({7})
# setA.add(7)
# print(setA)

# setA.update([9, 11, 13]) # add more than one thing
# print(setA)

# setA = {1, 2, 3}
# setB = {3, 4, 5}
# print(setA.union(setB))
# print(setA.intersection(setB))
# print(setA.difference(setB))
# print(setA.symmetric_difference(setB))

# DICTIONARIES
my_dict = {'a':11, 'b':15, 'c':-42}
# print(my_dict.keys())
# print(my_dict.values())
# print(my_dict.items())

# print(my_dict[0])
# print(my_dict['b'])

# print('z' in my_dict.keys())