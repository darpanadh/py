#object oriented programming 
#class is a blueprint for creating objects


# #creating class
# class Student:
#     name="Darpan"
# #creating objects(instance)
# s1=Student()
# print(s1.name)


# class Car:
#     color="red"
#     brand="bmw"
# car1=Car()
# print(car1.color)
# print(car1.brand)

#constructor-executed when object is created
# def __init__(self,fullname) #constructor
#self is the reference to the object of the class and use to access variable within class

# class Student:
#     def __init__(self,name ,marks):
#         self.name=name
#         self.marks=marks
#         print("Adding new marks in database")

# s1=Student("karan",97)
# print(s1.name,s1.marks)

# s2=Student("arjun",90)
# print(s2.name,s2.marks)


#  def __init__(self):    #default constructor
#  def __init__(self,name ,marks):    #parameterized constructor

#methods-functions that belong to object
#creating class

# class Student:
#     def __init__(self,fullname):
#         self.name=fullname
        
#     def hello(self): #method
#         print("hello",self.name)

# #creating object
# s1=Student("Karan")
# s1.hello()


# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
    
#     def welcome(self):
#         print("Welcome student,",self.name)
    
#     def get_marks(self):
#         print("Your marks is:",self.marks)

# s1=Student("Darpan",100)
# s1.welcome()
# s1.get_marks()


# #create student class that take name and marks of 3 subjects as arguments in constructor.
# # THen create a method to print the average

# class Student:
#     def __init__(self,name,marks): 
#         self.name=name
#         self.marks=marks
    
#     def get_avg(self):
#         sum=0
#         for i in self.marks:
#             sum+=i
#         print("hello",self.name," Your Average is:",sum/3)

# s1=Student("Darpan",[99,98,97])
# s1.get_avg()

# s2=Student("abcd",[50,80,100])
# s2.get_avg()

# s1.name="DA"  #changes the name (attribute) of the object s1
# s1.get_avg()


#Static methods- methods that donot use the self parameter
#they work at class level not object level 
#use @staticmethod to use this-it convert function to be a static method

# class Student:
#     @staticmethod      #decorator
#     def college():
#         print("HEllo ")
# s1=Student()
# s1.college()


#Abstraction- hiding the implementation details of a class and only showing the essential features to the user

#Encapsulation-Wrapping data and functions into a single unit(object)

# #Abstraction
# class Car:
#     def __init__(self):
#         self.acc=False
#         self.clutch=False
#         self.brk=False
    
#     def start(self):
#         self.clutch=True
#         self.acc=True
#     print("Car started")

# car1=Car()
# car1.start()    


#create account class with 2 attributes- balance and account no. 
# Create methods for debit,credit,and printing the balance


class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc
    
    def debit(self,amount):
        self.amt=amount
        self.balance-=self.amt
        print("Rs.",self.amt,"was debited from your account")
        print("Total balance =",self.get_balance())
        
    def credit(self,amount):
        self.balance+=amount
        print("Rs.",amount,"was credited to your account")
        print("Total balance =",self.get_balance())
    
    def get_balance(self):
        return self.balance
    
acc1=Account(10000,12345)
acc1.debit(999)
acc1.credit(10000)
print("Balance:",acc1.balance)
print("Account no:",acc1.account_no)
    
    
    
        
        

