#function 
#syntax:  def func_name(parameter 1, parameter 2) #function definition
#           #some work
# return val
#func_name(arg1,arg2) #function call

# #calculate sum using function
# def sum(a,b):
#     s=a+b
#     return s
# print(sum(5,10)) 


# #calculate the average of 3 numbers 
# def avg(a,b,c):
#     s=a+b+c
#     return s/3
# print(avg(1,2,3)) 

# #wap to print the length of a list
# cities=["bharatpur","pokhara","kathmandu","qwerty"]
# nums=[1,2,3,4,5,6,7,8]
# def print_len(list):
#     print(len(list))
# print_len(cities)
# print_len(nums)


# #wap to print the elements of a list in a single line(list is the parameter)
# cities=["bharatpur","pokhara","kathmandu","qwerty"]

# def print_list(list):  
#     for item in list:
#         print(item,end=" ") #space as a separator
        
# print_list(cities)
# print() #for new line after function call

# #wap to find the factorial of a number
# n=5
# def calc_fact(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)
# calc_fact(5)


# #wap to convert usd to nrs
# def converter(usd):
#     nrs=usd*140
#     print(usd, "USD=",nrs,"NRS")
# converter(57)

# #wap to take number input and print "Even" for even number and "Odd" for odd

# n=int(input("Enter the number: "))
# def check(n):
#     if (n%2 == 0):
#         return("EVEN")
#     else:
#         return("ODD")
# print(check(n))


#recursive function
def show(n):
    if (n==0):
        return
    print(n)
    show(n-1)
show(7)





