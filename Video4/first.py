# Dictionary and Set in python

# Dictionaries are used to store data values in key:value pairs
# They are unordered, mutable(changeable) & don't allow duplicate keys


# info = {
#     "name":"Raghav",
#     "cgpa":9.4,
#     "marks":[98,87,95]
# }



# print(type(info))
# print(info["name"])

# info["name"] = "Raghav Chauhan" #overwrite
# info["surname"] = "Raghav chauhan"

# print(info)

# # null dict

# null_dict = {}
# null_dict["name"] = "new one"
# print(null_dict)



# nested Dictionaries

# student = {
#     "name":"Raghav Chauhan",
#     "score":{
#         "phy":98,
#         "Math":78,
#         "chem":90
#     }
# }

# # print(student["score"]["Math"])

# # print(list(student.keys()))

# # print(len(student))
# # print(len(list(student.keys())))

# # print(list(student.values()))

# # print(list(student.items()))


# # print(student["name2"]) #error
# print(student.get("name2")) #no error -> None

# student.update({"city":"Delhi"})

# print(student)

 




#  Sets in python

# Set is the collection of the unordered items.
# Each element in the set must be unique & immutable
 

# We can store int float str tuple and string inside the set because these are immutable
# but we can not add the list and dict inside the set because these are mutable



# collect = {1,2,3,4,4,"hello","world"}

# print(collect)
# print(type(collect))


#  how to create an empty set

# col = set()
# col.add(1)
# col.add(2)
# col.add(1)
# col.add(4)
# col.add(5)

# print(col)
# col.remove(1)
# print(col)
# col.pop() # remove any one random value
# print(col)


# set.union(set2)
# set.intersection(set2)


# set1 = {1,3,4,6,7}
# set2 = {2,1,4,7,5}

# print(set1.union(set2))
# print(set1.intersection(set2))


# Q1 store following word meanings in a python dicitonary:

# dict = {
#     "table":["a piece of furniture","list of facts & figures"],
#     "cat" : "a small animal"
# }

# print(dict)


# set values comparison

# values = {9,9.0}
# print(values)
# it will print only single element which is 9

# to store differently

# values = {9,"9.0"}
# print(values)



# other sollution

values = {
    ("float",9.0),
    ("int",9)
}

print(values)