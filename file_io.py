#open,read and close file
# f=open("file_name","mode") r=read mode , w=write mode -default=read
# data=f.read() #to read
# f.close()
#rb mode for read binary file -default textfile

#reading in a file
# f=open("demo.txt","r")
# data=f.read()
# data1=f.read(4)    #read first 4 character only
# data=f.readline() #read one line at a time
# print(data)
# print(type(data))
# f.close()

#writing in a file
#if no file exist while writing then python creates the file automatically
# f=open("demo.txt","w")
# f.write("THis is the new line...") #overwrite entire file

# f=open("demo.txt","a")  #append mode
# f.write("\n using append mode it will add along with previous line")
# f.close()

#r+ mode for both reading and writing- pointer is at beginning of file
# f=open("demo.txt","r+")
# f.write("abc") #abc overwrite the file from the beginnig position 
# print(f.read()) #here pointer is at s so start to read from s not abc
# f.close()

# #w+ mode all data is truncated/cleared
# #a+ mode pointer is placed at the end of the file


# #with syntax
# with open("demo.txt","r") as f: #read file using with
#     data=f.read()   #the value return from file is f and can be worked with f further
# #with automatically close the file

# with open("demo.txt","w") as f: #open file in write mode
#     f.write("new data")


#Deleting a file
#can be performed using os module
#cannot delete using f.delete()

# g=open("sample.txt","w")  
# g.write("THis is going to be  deleted")

# #deleting sample.txt
# import os
# os.remove("sample.txt") #deleted


#practice code

# #create a new file "practice.txt" and add the data
# f=open("practice.txt","w")
# f.write("Hi everyone\nwe are learning file I/O\nusing java\nI like programming in java")

#wap that replace all occurences of java with python 

# with open("practice.txt","r") as f: 
#     data=f.read() 
# new_data=data.replace("java","python")
# print(new_data)

# #now to override the data in the file with the new data
# with open("practice.txt","w") as f: 
#     f.write(new_data)
    
    
# #search if the word "learning" exist in the file or not
# word="learning"
# with open("practice.txt","r") as f:
#     data=f.read()
# if (data.find(word)!= -1):
#     print("found")
# else:
#     print("Not found")    

# def check():
#     word="learning"
#     data=True
#     line_no=1
#     with open("practice.txt","r") as f:
#         while data:
#             data=f.readline()   #file read line by line
#             if(word in data):
#                 print(line_no)
#             line_no+=1  
    
#     return -1
# print(check())

#from a file containing number separated by comma print the count of even number

# with open("practice.txt","r") as f: 
#     data=f.read()
#     print(data)
#     num=""
#     for i in range(len(data)):
#         if (data[i]==","):
#             print(int(num))
#             num=""
#         else:
#             num+=data[i]
#another method

with open("practice.txt","r") as f: 
    data=f.read()
    print(data)
    
    nums=data.split(",") #.split split the string into substrings here separated by comma
    count=0
    for val in nums:
        if(int(val)%2==0):
            count+=1
print("Total even:",count)
    





