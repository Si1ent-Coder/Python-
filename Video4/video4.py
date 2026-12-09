
# List in python

# a = int(5)
# print(a)


# a = 5
# print(id(a)) # print the memory address of a 



# L = [1,2,3]


# print(id(L[0]))
# print(id(1))


# L1 = [1,2,3,1]
# L2 = [3,2,1]

# print(L1[1:])
# print(L1 == L2)


# Empty List
# print([])

# 1D List
# print([1,2,3,4,5])


# 2D List
# print([1,2,2,[3,4]])


# Heterogenous List
# print([1,2,4,"Hii" , 5+3j,8.00])

# Using Type conversion
# print(list('hello'))


# L = [1,2,3,[4,5]]

# print(L[3][0])
# print(L[-1][0])


# L = [1,2,3,4]
# print(L[-len(L)::2])

# L.append(45)
# print(L)

# L.append([4,5])
# print(L)

# L.extend([6,7,8])
# print(L)

# L.insert(1,45)
# print(L)
# L.extend('delhi')
# # It like to append single items at the last

# print(L)

# L[2] = "Raghav"
# print(L)


# del(L)
# print(L)

# del L[:-1:]
# print(L)


# L.pop()
# print(L)
# L.remove(2)


# print(L)

# L.clear()
# print(L)





# L1 = [1,2,3]
# L2 = [4,56,6]


# Contcatinating

# print(L1+L2)
# print(L1*3)

# print(5 in L1)

# L3 = [3,25,5,64,[7,9]]
# print(7 in L3)
# print([7,9] in L3)


#  loops in List

# for i in L3:
#     print(i,end=" ")


# List Functions mainly work on the homogenous data

# L = [1,2,3,4,5,87,23,56,8,0]
# 
# print(len(L))
# print(min(L))
# print(max(L))

# print(sorted(L,reverse=True)) #make a new sorted List in the memory 
# # print(L.count(5))
# # print(L.index(1))

# print(L)

# # Permananently sort
# L.sort()
# print(L)


# shallow copy

# L1 = L.copy()
# L1[0] = 'ragj'



# print(L)
# print(L1)



# L1 = [[1,2],[2,3]]

# L2 = L1.copy()

# L2[0][0] = 54

# print(L1)
# print(L2)


# List Comprehension
# List Comprehension provides a concise way of creating lists.


# add 1 to 10 numbers in a list

# l = []
# for i in range(1,11):
#     l.append(i)

# print(l)


# L = [i for i in range(1,11)]
# print(L)


# scalar multiplication on a vector

v = [2,3,4]
s  = -3
sc  = 3


# print(v*s) # this will give a empty list
# print(v*sc) # this will give the three times of the list


# d = [s*i for i in v]
# print(d)

# L = [1,2,3,4]
# L = [i*i for i in L]

# print(L)


# a = [i for i in range(1,51) if i % 5 == 0]

# print(a)



# nested if with the list comprehension

