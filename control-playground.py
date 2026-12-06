# #### IF STATEMENTS

x = 5

# if x == 5:
#     print('x is 5')
# x = 2
# if x < 3:
#     y = 2
#     print(x + y)

# if x != 100:
#     print(f"The value {x} is not equal to 100")

# #### COMBINING BOOLEAN EXPRESSIONS IN AN IF STATEMENT

x = 11
# if x > 0 and x < 10:
#     print(x, " is between 0 and 10")

x = -1

# if x > 0 or x < 10:
#     print(x)

# if not(x > 0 and x < 10):
#     print(x, " isn't between 0 and 10")


# ##### If - ELSE STATEMENTS

# x = 42
# if x > 100:
#     print(x)
# else:
#     print("The value {} is not larger than 100".format(x))


# ##### IF - ELIF - ELSE

# x = 7
# if x < 0:
#     print("Negative number")
# elif x > 0:
#     print("Positive number")
# else:
#     print("Zero")


# x = -1
# if x > 0:
#     if x % 2 == 0:    # x modulus 2 - even numbers mod 2 are zero
#         print("positive even number")
#     else:
#         print("positive odd number")
# else:
#     print("non-positive number")


# ##### WHILE LOOPS

# x = 1
# while x < 10:
#     print(x)
#     x += 1       # What if we did x -= 1 ??

# my_list = ["cat", "dog", "fish", "iguana"]
# while my_list:
#     print(my_list)
#     my_list.pop(1)        # What does list.pop(0) do?

# while True:
#     print("Happy Birthday")         # ctrl+c will terminate a proces...

# ##### FOR LOOPS

my_list = ["cat", "dog", "fish", "iguana"]
# for animal in my_list:
#     print(animal.upper())
# my_list = ["cat", "dog", "fish", "iguana"]
# for animal in my_list:
#     if len(animal) > 3:
#         print(animal.upper())
#     else:
#         print(animal)

# for i in range(10):
#     print(i)

# for i in range(1,10):
#     print(i)

# for i in range(1,10,3):   #range(start, stop, step)
#     print(i)

# for i in range(10):
#     if i == 5:
#         break       # the loop will end entirely
#     print(i)

# for i in range(10):
#     if i == 5:
#         continue    # the remaining commands won't be done for this step
#     print(i)

for i in range(10):
    if i % 2 == 0:
        print(i)
    elif i < 5:
        pass     # maybe we don't know yet what we want the program to do here...
    else:
        print('hello', i)

