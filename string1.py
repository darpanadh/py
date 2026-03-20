#for string "" , ' ' and """  """ can be used

# str= "hello world \nWelcome to python " #used for print in new line \n
# print(str)

# #for concatenation of string we use + operator
# str1="Hello"
# str2="World"
# print(str1+str2)    #HelloWorld

# print(len(str1)) #to find the length of string

# #Indexing in string  -> starts from 0
# str="Learning Python"
# print(str[2])  #print a 
# # Replacing the string character with any character is not possible


# String functions
str1="hello world welcome to python"
print(str1.endswith("python")) #true if string ends with python else false
print(str1.capitalize()) #convert first character to uppercase

print(str1.replace("hello","hi")) #replace hello with hi
print(str1.replace("o","a")) #replace all o with a
print(str1.find("world")) #return the starting index of the found word else -1
print(str1.count("el")) #count the number of times el occurs in the string
