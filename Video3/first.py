# List in python
# A built-in datatypes that stores set of values
# it can stores element of different datatypes



# List is mutable in python 

# l1 = ["Raghav",98,"Arpit",97.5]

# print(type(l1))
# print(l1)

# print(l1[2])
# l1[2] = "Thakurs"
# print(l1)


# adding element to list
# l1.append(5)
# print(l1)

# deleting element from list

# l1.pop(2)
# l1.pop()
# print(l1)


# String Slicing

# print(l1[1:])


# List Methods

# l1 = [2,1,3]
# l1.append(4)

# # print(l1.sort())
# # print(l1)
# # print(l1.sort())

# # l1.sort(reverse=True)
# # print(l1)

# # l1.reverse()
# # print(l1)

# l1.insert(3,7)
# print(l1)


# l1.remove(1) # removes first occurence of element
# print(l1)

# l1.pop(2) # removes element at idx
# print(l1)







# Tuples in Python

# A built-in data type that lets us create immutable sequences of values.

tup = (87,64,33,95,76)
print(type(tup))

# tup[0] =43 # not possible in python
# l1 = list(tup)
# print(tup)

# # correct way to create single element tupple
# # t1 = (1,)
# # print(type(t1))

# print(l1)
# l1[0] = 4
# print(l1)

# #slicing
# print(tup[1:3])


# to find the first occurence of an element
# print(tup.index(33))
# #to find the no of times the element in the tuple
# print(tup.count(33))




# write a program to ask the user to enter name of their 3 favourite movies & store them in a list

# movie1 = input("Enter your first Movie1 ")
# movie2 = input("Enter your first Movie2 ")
# movie3 = input("Enter your first Movie3 ")

# movies = []
# movies.append(movie1)
# movies.append(movie2)
# movies.append(movie3)

# print(movies)



#  to check palindrome

# str = "RaR"

# if(str==str[::-1]):
#     print("True")
# else:
#     print("False")


l1 = [1,2,2,1]
l2 = l1.copy()
l2.reverse()

if(l1==l2):
    print("True")

else:
    print("False")

