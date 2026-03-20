#del keyword- used to delete object properties or object itself

# class Student:
#     def __init__(self,name):
#         self.name=name
# s1=Student("Darpan")
# print(s1.name)
# del s1.name  #s1.name deleted
# print(s1.name)


#private attributes and method

# #here acc no and acc pass is visible to outside the class and it decerease the security
# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no=acc_no
#         self.acc_pass=acc_pass

# acc1=Account("12345","abcde")
# print(acc1.acc_no)
# print(acc1.acc_pass)

# #so we use private attribure and to use this use "__before the acc_pass here "
# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no=acc_no
#         self.__acc_pass=acc_pass #acc_pass become private
    
#     def reset_pass(self):
#         print(self.__acc_pass)

# acc1=Account("12345","abcde")
# print(acc1.acc_no)
# # print(acc1.__acc_pass)#couldnot access the acc_pass cannot access outside class 
# print(acc1.reset_pass()) #could access the password through reset password as it is inside class


# class Person:
#     __name="anonymous"
    
#     def __hello(self):
#         print("Hello person")
        
#     def welcome(self):
#         self.__hello()
        
# p1=Person()
# print(p1.welcome())


#Inheritance-child class derive the properties of the parent class
# class Car:  #parent class
#     -----
# class Toyota(Car):  #child class which take properties of parent class i.e Car
#     ------

# class Car:
#     color="black"
#     @staticmethod
#     def start():
#         print("car started")
    
#     @staticmethod
#     def stop():
#         print("csr stopped")
    
# class Toyota(Car):
#     def __init__(self,name):
#         self.name=name 

# car1=Toyota("fortuner")
# car1=Toyota("abcd")         

# print(car1.start())
# print(car1.color)


# Types of inheritance:
#     single inheritance - one parent(base) class and one child(derived) class is derived from it

#     multi-level inheritance- one base class (A),its child class(B) and again B has its child class(C) 
#   i.e properties of A and B transferred to C

#     multiple inheritance- a child class having multiple parent class and inhereting from multiple class

# #multilevel inheritance
# class Car:
#     @staticmethod
#     def start():
#         print("Car started")
    
#     @staticmethod
#     def stop():
#         print("car stopped")

# class Toyota(Car):
#     def __init__(self,brand):
#         self.brand=brand

# class Fortuner(Toyota):
#     def __init__(self,type):
#         self.type=type

# car1=Fortuner("diesel")
# car1.start()


# #multiple inheritance
# class A:
#     varA="welcome to class A"
    
# class B:
#     varB="welcome to class B"

# class C(A,B):
#     varC="welcome to class C"
    
# c1=C() 
# print(c1.varC)
# print(c1.varA)
# print(c1.varB)


#Super method- used to access the method of the parent class

# class Car:
#     def __init__(self,type):
#         self.type=type
    
#     @staticmethod
#     def start():
#         print("Car started")
    
#     @staticmethod
#     def stop():
#         print("car stopped")

# class Toyota(Car):
#     def __init__(self,name,type):
#         self.name=name  
#         super().__init__(type)
#         super().start()

# car1=Toyota("prius","electric")
# print(car1.type)



# #class method- sued to change the class properties
# class Person:
#     name="anonymous"

#     # def changeName(self,name):
#     # self.name=name  #couldnot change the name to ram
#         # Person.name=name  #it change the class name to ram
#         # self.__class__.name="Ram"   #this also changes the class name to ram . both can be used
        
#     @classmethod
#     def changeName(cls,name):
#         cls.name=name   #change in class directly
            

# p1=Person()
# p1.changeName("Ram")
# print(p1.name)
# print(Person.name)


# #property (decorator)
# class Student():
#     def __init__(self,phy,chem,math):
#         self.phy=phy
#         self.chem=chem
#         self.math=math
#         self.percentage= str((self.phy+ self.chem+ self.math) /3)+"%"
    
#     def calcPercentage(self):
#         self.percentage= str((self.phy+ self.chem+ self.math) /3)+"%"
#         print("Percentage:",self.percentage)

# s1=Student(98,97,96)
# print(s1.percentage)

# s1.phy=15
# print(s1.phy) #on changing phy marks the percentage changes
# s1.calcPercentage()


# #better option of this which changes in percentage after change in marks using property

# class Student():
#     def __init__(self,phy,chem,math):
#         self.phy=phy
#         self.chem=chem
#         self.math=math
        
#     @property   
#     def percentage(self):
#         return str((self.phy+ self.chem+ self.math) /3)+"%"
    
# s1=Student(98,97,96)
# print(s1.percentage)

# s1.phy=15
# print(s1.percentage)    #percentage return with updated value



#polymorphism
#operator overloading - same operator is allowed to have different meaning according to the context

#complex number
#using dunder funciton

# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
    
#     def showNumber(self):
#         print(self.real,"+",self.img,"j")
    
#     def __add__(self,num2): #dunder function using __add__
#         newReal=self.real + num2.real
#         newImg=self.img + num2.img 
#         return Complex(newReal,newImg)
    
# num1=Complex(1,2)
# num1.showNumber()

# num2=Complex(2,5)
# num2.showNumber()

# num3=num1+num2
# num3.showNumber()

#similarly dunder function are:
# subtraction= a.__sub__(b)
# multiplication= a.__mul____(b)
# division= a.____truediv(b)
# a%b modular division= a.__mod____(b)



#practice qsn

# Define a circle class to create a circle with radius r using constructor
# Define an Area() method of the class which calculates the area of the circle
# Define a Perimeter() method of the class which allows you to calculate the perimeter of the circle

# class Circle():
#     def __init__(self,radius):
#         self.radius=radius
    
#     def Area(self):
#         return 3.14* self.radius**2
    
#     def perimeter(self):
#         return 2*3.14*self.radius

# c1=Circle(3)
# print("Area:",c1.Area())
# print("Perimeter:",c1.perimeter())


#Define an employee class with attributes role,department and salary.THis class also has showdetails() method
#create an engineer class that inherits properties form employee and has additional attributes :name & age

# class Employee():
#     def __init__(self,role,dep,sal):
#         self.role=role
#         self.sal=sal
#         self.dep=dep
    
#     def showDetails(self):
#         print("Role=",self.role)
#         print("Department=",self.dep)
#         print("Salary=",self.sal) 
    
# class Engineer(Employee):
#         def __init__(self,name,age):
#             self.name=name
#             self.age=age
#             super().__init__("Engineer","IT"," 75000")
            
#             print("Age =",self.age)
#             print("Name =",self.name)
    
# # e1=Employee("accountant","Finance","60000")
# # e1.showDetails() 

# c2=Engineer("Darpan","20")
# c2.showDetails()



#Create a class called Order which stores item and its price
#use dunder function __gt__() to convey that:
#   order1 > order2 if price of order1 > price of order 2

class Order():
    def __init__(self,item,price):
        self.item=item
        self.price=price
    
    def __gt__(self,odr2):
        return self.price>odr2.price

odr1=Order("Chips","20")
odr2=Order("Tea","15")

print(odr1 > odr2)