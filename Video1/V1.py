

# print("Raghav Chauhan")
# print('Hello',1,4.5,True)
# print('Hello',1,4.5,True,sep='/')

# print("Hello",end=" ")
# print("World")


# name = "Raghav Chauhan"
# print(name)


# Dynamic Binding

# a = (int)(5)
# print(a)
# a = "Raghav"
# print(a)

# a,b,c =1,2,3
# print(a,b,c)

# a=b=c=5
# print(a,b,c)

# a = input('Enter your name ')
# print(a)

# a = int(input("Enter the first name \n"))
# b = int(input("Enter your second number \n"))

# c = a+b
# print(c)
# print(type(c))


# a = int(4+5j) # error
# print(a)


# print(type((int)('5')),(int)('5')) # Explicit type casting


# Literals

# a = 0b1010 #binary Literals
# b = 100  #Decimal Literals
# c = 0o310 # octal Literals
# d = 0x12c #Hexadecimal Literals

# Float Literal
# a = 1.4
# b = 1.5e2 # 1.5 * 10^2
# c = 1.5e-3 # 1.5*10^-3


# Complex Literal
# x = 1+3.14j
# print(x,x.imag,x.real)


# print(5//2)

# print(5%2)
# print(5%-2)


# print(5**2)

# print(2 & 3)
# x = 5
# print(x << 2)



# Bitwise xor

# print(2 ^ 3)

# Bitwise Not(~)

# print(~3) # it gives the second complement of the number


# Membership operator

# print('D' in "Delhi")

# print("D" not in "Delhi")



# Program - Find the sum of a 3 digit number entered by the user

# num1 = int(input("Enter a 3 digit number\n"))

# a = num1%10
# num1//=10
# b = num1%10
# num1//=10
# c = num1

# print(a+b+c)



# Conditional Statement in Python

# email = input("Enter your email\n")
# password = input("Enter Password")

# if email == "1raghav.chauhan@gmail.com" and password == '1234' :
#     print("This is DashBoard baby")
# else:
#     print("Login Failed")





# email = input("Enter your email\n")
# password = input("Enter Password\n")

# if email == "1raghav.chauhan@gmail.com" and password == '1234' :
#     print("This is DashBoard baby")
# elif email == "1raghav.chauhan@gmail.com" and password != '1234':
#     print("password is incorrect")
# else:
#     print("Login Failed")




#  menu driven calculator

# fnum = int(input('Enter the 1st number\n'))
# snum = int(input('Enter the operation\n'))

# op = input('Enter the operation\n')

# if op == '+':
#     print(fnum+snum)
# elif op == '-':
#     print(fnum-snum)
    
# elif op == '*':
#     print(fnum*snum)
# elif op == '/':
#     print(fnum//snum)



# Modules in Python


# math
# import math
# print(math.factorial(5))



# keyword
# import keyword

# print(keyword.kwlist)


# random

# import random
# print(random.randint(1,100))


# datetime

# import datetime

# print(datetime.datetime.now())


# modules

# help('modules')




#  Loops in python
# while loop
# for loop





# while loop
# number = int(input('enter the number\n'))

# i = 1
# while i < 11:
#     print(i," X ",number," = ",i*number)
#     i+=1
# else:
#     print("number is not in the range of loop boundary")


# number guessing game

# import random

# jackpot = random.randint(1,100)

# guess = int(input("guess a number\n"))


# count = 1

# while guess != jackpot:
#     if guess < jackpot:
#         print("lesser number")
#     else:
#         print("greater number")
#     count += 1

#     guess = int(input("guess again\n"))


# print("You guess in ",count,"times and the number was",jackpot)




# for loop in python


# for i in range(10,0,-1):
#     print(i,end=" ")




# program to find the population before 10 years

# curr_pop = 10000

# for i in range(10,0,-1):
#     print(i,curr_pop)
#     curr_pop = curr_pop//1.1