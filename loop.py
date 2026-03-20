# #while loop
# i=1
# while i<=5:
#     print("Hello world")
#     i+=1

# #print the elements using a loop(1,4,9,16,25)
# i=1
# while (i<=10):
#     print(i**2)
#     i+=1

# print the elements of the following list using a loop

# num=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while (idx<len(num)):
#     print(num[idx])
#     idx+=1

# search for a number x in this tuple using loop:
# [1,4,9,16,25,36,49,64,81,100]

# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# x = int(input("Enter the number: "))
# idx = 0
# while (idx < len(num)):
#     if (x == num[idx]):
#         print("The position of the number is", idx + 1)
#     else:
#         print("finding")
#     idx += 1
    
    
#break and continue 
#break-used to terminate the loop 
#continue= terminate the current iteration and continues execution of loop with the next iteration


#For loop - used for sequential traversing

# nums = [1,2,3,4,5]
# for num in nums:
#     print(num)

# str = "darpan"
# for ch in str:
#     print(ch)

#for loop with else
# str="darpan"
# for ch in str:
#     print(ch)
# else:
#     print("Hello")


#print the elements of the following list  using a loop
# list=[1,4,9,16,25,36,49,64,81,100]
# for val in list:
#     print(val)
    

# #search for number c in tuple using loop
# x=int(input("Enter your number:"))
# list1=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# for val in list1:
#     if (val==x):
#         print("Value found at index", idx)
#         break
#     idx+=1 
# else:
#     print("not found")


#Range()-return a sequence of number starting from 0 by default and increment by 1 stops before a number
#range(start,stop,step)

# seq=range(5)
# for i in seq:
#     print(i)
    
for i in range(10):#range(stop)
    print(i)





# #while loop
# i=1
# while i<=5:
#     print("Hello world")
#     i+=1

# #print the elements using a loop(1,4,9,16,25)
# i=1
# while (i<=10):
#     print(i**2)
#     i+=1

# print the elements of the following list using a loop

# num=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while (idx<len(num)):
#     print(num[idx])
#     idx+=1

# search for a number x in this tuple using loop:
# [1,4,9,16,25,36,49,64,81,100]

# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# x = int(input("Enter the number: "))
# idx = 0
# while (idx < len(num)):
#     if (x == num[idx]):
#         print("The position of the number is", idx + 1)
#     else:
#         print("finding")
#     idx += 1
    
    
#break and continue 
#break-used to terminate the loop 
#continue= terminate the current iteration and continues execution of loop with the next iteration


#For loop - used for sequential traversing

# nums = [1,2,3,4,5]
# for num in nums:
#     print(num)

# str = "darpan"
# for ch in str:
#     print(ch)

#for loop with else
# str="darpan"
# for ch in str:
#     print(ch)
# else:
#     print("Hello")


#print the elements of the following list  using a loop
# list=[1,4,9,16,25,36,49,64,81,100]
# for val in list:
#     print(val)
    

# #search for number c in tuple using loop
# x=int(input("Enter your number:"))
# list1=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# for val in list1:
#     if (val==x):
#         print("Value found at index", idx)
#         break
#     idx+=1 
# else:
#     print("not found")


#Range()-return a sequence of number starting from 0 by default and increment by 1 stops before a number
#range(start,stop,step)

# seq=range(5)
# for i in seq:
#     print(i)
    
# for i in range(10):#range(stop)
#     print(i)
    
# for i in range(2,10):#range(start,stop)
#     print(i)
    
# for i in range(2,10,2):#range(start,stop,step)
#     print(i)
    

# #wap to print numbers form 1 to 100 
# for i in range(1,101):
#     print(i)
    
# #wap to print numbers form 100 to 1 
# for i in range(100,0,-1):
#     print(i)


# #wap to print the multiplication of number n
# n=int(input("Enter the number:"))
# for i in range(1,11):
#     print(i*n)

#pass statement-it is a null statement that store nothing

# for i in range(5):
#     pass
# print("Loop skipped")

#wap to find the sum of first n numbers
n=int(input("Enter the number: "))
sum=0
for i in range(1,n+1):
    sum+=i
print("sum is", sum)


