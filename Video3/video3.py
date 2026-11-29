

# sum of the nth term

#  1/1! + 2/2!+...

# n = int(input("Enter the number\n"))


# sum = 0
# fact = 1
# for i in range(1,n+1):
#     fact *= i
#     sum += i/fact


# print("The sum of the first",n,"sequence = ",sum)



# nested loops 
# loop inside another loop

# dimaond pattern

# n = int(input("Enter the number of n\n"))

# for i in range(1,n+1):
#     for j in range(n - i):
#         print(" ", end=" ")
#     for j in range(1,2*i):
#         print("*",end=" ")
#     print()


# for i in range(n-1,0,-1):
#     for j in range(n - i):
#         print(" ", end=" ")
#     for j in range(1,2*i):
#         print("*",end=" ")
#     print()



# Loop Control Statement
# break
# continue
# pass



# Prime number in a range

# lower = int(input("Enter the lower number\n"))
# upper = int(input("Enter the upper number\n"))


# for i in range (lower,upper+1):
#     flag = False
#     if(i==1):
#         flag = True
#     elif(i != 2):
#         for j in range(2,i):
#             if i % j ==0:
#                 flag = True
#                 break
#     if(not flag):
#         print(i,end=" ")




# Strings str()

# positive indexing

# a = "Raghav Chauhan"

# print(a[-1])



# Slicing 
# s = "hello world"
# # print(s[::-1])
# print(s[-1:-6:-1])


# s = "hello world"
# # s[0] = 'H'  # strings are immutable

# a = s.replace("h","H")
# # del(s) # deleting the string
# # del s[-1:-5:2]
# print(a)
# print(s)




# operators on string
# Arithmetic Operations
# Relational Operations
# Logical Operations
# Loops on Strings
# Membership Operations


# print("name"+"Raghav")
# print("Rag"*4)

# print("delhi" != "delhi")
# print("Mumbai">"pune")

# print(ord('a'))

# print('hello' and 'world')
# print('hello' or 'world')
# print("" and 'Raghav')
# print("" or 'Raghav')


# a = "Raghav Chauhan"

# for i in range(len(a)):
#     print(a[i],end="")

# print("ag" in a)



# In Python, an iterable is an object that you can traverse or iterate over one element at a time.

# a = "Raghav Chauhan"
# print(len(a))
# print(max(a))
# print(min(a)) # _
# print(sorted(a)) # return list
# print(sorted(a,reverse=True))


# Functions Specific to String

# a = "Raghav chauhan"
# print(a.capitalize())
# print(a.title())
# print(a.upper())
# print(a.swapcase())




# str = "my name is raghav"

# print(str.count('a'))
# print(str.find('a'))
# print(str.index('is'))
# print(str.startswith('is'))
# print(str.endswith('is'))




# format function in the string

# str  = " Hi my name is {} and I am a {}"
# name = "Raghav"
# st = "student"

# print(str.format(name,st))
# print(str)


# isalnum/isalpha/isdigit/isidentifier

# str = "name1234"

# for i in range(len(str)):
#     print(str[i].isalnum())



# split/join

# name = "hi my name is raghav"

# print(name.split())
# print(name.split('i'))
# print(name.split(' '))


# print ("-".join(name))
# print (name.join("-R"))
# print (name.join("-"))

# str.replace("","")

# print(name.replace("name","raxa"))


# strip() removing leading and trailing spaces

# name ="   raghav     "

# print(name)
# print(len(name.strip()))




#  Video 4 String Questions

# exracting name from the email

# email = input("Enter your email ")

# pos = email.index("@")
# print(email[:pos])


#  Write a program which can remove a particular character from the string

# s = input("Enter your string\n")

# term = input("Which you would like to remove \n")

# result = ""
# for i in s:
#     if i != term:
#         result+=i


# print(result)



# write a program weather a string is palindrome or not

# s = input("Enter the string \n")

# p = s[::-1]

# print("The string is ",p == s," Palindrome")


# Write a program to count the number of words in a string without split()


# s = "hi how are you"

# # print(len(s.split()))

# count  = 1

# for i in s:
#     if i == ' ':
#         count = count + 1

# print(count)


# Write a python Program to convert  a string to title case without using the title()

# s = "hi hoW are you"

# a = 0
# result = ""

# for i in s:
#     if i != " " and a == 0:
#         # result += (i.capitalize())
#         if ord(i) > 90:
#             result += chr(ord(i)-32)
#         else:
#             result += i
#         a += 1
#     elif i == " ":
#         result += i
#         a = 0
#     else:
#         if ord(i) < 97:
#             result += chr(ord(i)+32)
#         else:
#             result += i


# print(result)
        

print(type(str(123)))
