#  File Handling in the python 
#  File input/output in python


# Python can be used to perform operations on a file


#  Open, read & close File

# We have to open a file before reading or writing

#  f = open("file_name","mode")

# data = f.read()
# f.close()


# if the file is not in the same folder than we have to give the complete path of the folder


# f = open("demo.txt","r")

# # data = f.read()
# data = f.read(5) # number of characters
# print(data)

# f.close()



# 'r'	open for reading (default)
# 'w'	open for writing, truncating the file first
# 'x'	create a new file and open it for writing
# 'a'	open for writing, appending to the end of the file if it exists
# 'b'	binary mode
# 't'	text mode (default)
# '+'	open a disk file for updating (reading and writing)



# Reading a File

f = open("demo.txt","r")

# data = f.read() # reads entire file
# data2 = f.readline() # reads one line at a time

# print(data)
# print(data2)



data = f.readline()
data1 = f.readline()

print(data)
print(data1)

f.close()