# #dictionary  # "key" : value #dictionary are mutable                                            

# info={              #only tuple can be made as key since it is not change
#     "key":"value",      #in dictionary and list element can be added so cannot be made as key
#     "name":"Darpan",
#     "age": 20,  
#     "hello": True,
#     "subject":["OS","DSA","NM","DC"],
#     "topics":("Python","AI","ML"),
#     12:"abcd"
# }
# print(info)
# print(type(info))       #dictionary key name is used to access value

# print(info["name"])
# print(info["subject"])    

# info["name"]="qwerty"
# print(info["name"])    

# null_dict={}
# print(null_dict)

#Nested dictionary

# student={
#     "name":"DA",
#     "subjects" : {
#         "phy": 100,
#         "chem":80,
#         "DSA": 90
#     }
# }


# #Dictionary methods
# mydict.keys() #returns all the keys of the dictionary
# mydict.values() #returns all the values of the dictionary
# mydict.items() #returns all the items of the dictionary in tuple form(key,value)
# mydict.get("Key") #returns the value of the key mentioned
# mydict.update({"key": "value"}) #updates the value of the key mentioned


# print(student["subjects"])
# print(student["subjects"]["phy"])  #nested dictionary 

# print(student.keys()) #to print  all the key of a dictionary
# print(list(student.keys())) #to typecast the dictionary into list
# print(len(student)) #to print the length of keys of the dictionary
# print(len(list(student.keys()))) #to print the length of keys of the dictionary the keys of dictionary is listed and then  length is find

# print(student.values()) #to print all the values of the dictionary
# print(student.items()) #to print all the items of the dictionary in tuple form(key,value)
# print(list(student.items())) #to typecast the items of dictionary into list

# pairs=list(student.items())
# print(pairs[0]) #to access the first item of the dictionary

# print(student["name"]) #to access the value of the key name

# print(student["namee"]) #it will give error since the key namee is not present in the dictionary
# print(student.get("namee")) #it will give none since the key namee is not present in the dictionary

# student.update({"city":"Bharatpur"}) #to add a new key value pair in the dictionary
# student.update({"name": "Darpan"}) #to update the value of the key name
# print(student)


#SET in python #each element in set in unique and immutable
#list and dictionary are mutable so they cannot be added in set

# collection={1,2,3,4,5,"hello"}  #contains only unique elements , unordered collection
# print(collection)
# print(type(collection)) 
# print(len(collection))

# collection1=set() #empty set 

#set is mutable but the elements of set are immutable

# set1= set()
# set1.add(1)
# set1.add(2)
# set1.add(10)

# # set1.add(3,4,5) #error since add function takes only one argument
# set1.remove(2)  #removes the element mentioned
# # set.clear(set1)  #clears the set
# print(set1.pop())  #removes and returns an arbitrary element from the set
# print(len(set1))
# print(set1)

#UNion and Intersection of sets
set1={1,2,3,4,5}
set2={4,5,6,7,8}
print(set1.union(set2))  #union of two sets
print(set1.intersection(set2))  #intersection of two sets

