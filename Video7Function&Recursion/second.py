# Recursion

# when a function calls itself repeatedly


# def show(n):
#     if n == 0:
#         return
#     print(n)
#     show(n-1)


# show(5)


# A lambda function in Python is a small anonymous function written in one line.


# square = lambda x: x * x

# print(square(5))


# *args and **kwargs are used in Python functions to accept a variable number of arguments.

# args collects extra values into a tuple.

# def add(*args):
#     print(args)
    
# add(1, 2, 3, 4)


# 2. **kwargs → Multiple Keyword Arguments

# kwargs collects named arguments into a dictionary.

# def details(**kwargs):
#     print(kwargs)

# details(name="Ram", age=21, city="Delhi")



# factorial

def fact(n):
    if( n == 0 or n ==1):
        return 1
    else:
        return n * fact(n-1)


print("The factorial is : ",fact(5))