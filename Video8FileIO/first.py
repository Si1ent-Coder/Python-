#  File Handling in the python 
#  File input/output in python


# Python can be used to perform operations on a file


#  Open, read & close File

# We have to open a file before reading or writing

#  f = open("file_name","mode")

# data = f.read()
# f.close()


# if the file is not in the same folder than we have to give the complete path of the folder

f = open("demo.txt","r")

data = f.read()
print(data)



