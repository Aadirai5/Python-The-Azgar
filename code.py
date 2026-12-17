'''
polymorphism is an oop concept that allows same method
,function or operator  to perform different actions depending
on the object or data type being used
'''

'''
# code without polymorphism
class Dog:
    def bark(self):
        print("bark")

class Cat:
    def meow(self):
        print("meow")
d=Dog()
c=Cat()
d.bark()
c.meow()
'''

'''
 # code with polymorphism
class Dog:                         #! ye example pe sound dono me define kiye gaya hai yani ki same action dono class ma ho rahe hai
    def sound(self):
        print("bark")                  
class Cat:
    def sound(self):
        print("meow")
d=Dog()
c=Cat()
d.sound()
c.sound()


 ways to achieve polymorphism
 1.method overloading
 2.method overrinding
 3.operator overloading
 '''
'''
# method overloading:
'''
'''
creating multiple methods with same name but different
number ot type of parameters called as method
overloading

class demo:
    def add(self,a,b):
        print(a+b)
    def add(self,a,b,c):
        print(a+b+c)        #! python sirf niche wale ko dekhte hai wo overloading support nhi krte latest method ko replace karate hai 
obj=demo()
obj.add(10,20,30)        

'''
#python cant support true method overloading
#it replaces all the previous methods with latest method
'''
class demo:
    def add(self,a,b):
        print(a+b)
    h=add          # monkey patching    #! monkey patching used to overcome overloading     def add(self,a,b,c):   
        print(a+b+c)
    
obj=demo()
obj.h(10,20)
obj.add(10,20,30)
'''

# method overirding:
'''
a child class provides its own implementation to a
method which is already defined in parent class
'''
'''
class Animal:
    def sound(self):
        print("Animal sound")
class Dog(Animal):
    def sound(self):
        print("bark")
obj=Dog()
obj.sound()
# operator overloading:
 '''
 #if + with  int =addition
 #if + String =concatenation
 #if + with list=merge
'''

'''
'''
a=10
b=20
print(a+b)
'''
'''
a="hello"
b="world"
print(a+b)
'''
'''
a=10
b=20
print(a+b)   +addintion 
print(type(a))
print(type(b))
'''
'''
class student:
    def __init__(self,marks):
        self.marks=marks
s1=student(80)
s2=student(90)
print(s1+s2)
'''
'''
class Student:
    def __init__(self,marks):
        self.marks=marks

    def __add__(self,other):
        return self.marks+other.marks   #magic method
s1=Student(80)
s2=Student(90)
print(s1+s2'''

#what is encapsulation
'''
encapsulation means wrapping data and method into a single
unit is called as encapsulation
'''
#without encapsulation
'''
class Bank:
    def __init__(self):
        self.balance=50000
obj=Bank()
obj.balance=-50000
print(obj.balance)
'''

#how to achieve encapsulation
'''
Access modifiers=access modifiers are used to control
the accessibility of variables and methods in class'''
#1.public
#2.protected
#3.private


#public: accessible from anywhere
'''
class Student:
    def __init__(self):
        self.name="cgc"
s=Student()
print(s.name)
'''

#protected:protect a member with single underscore
#syntax=_variable

# class Employee:
#     def __init__(self):
#         self._salary=10000
# emp=Employee()
# print(emp._salary)

'''

#private:

it start with double__ and dont give direct access
to anyone
systax=__variablename

class Bank:
    def __init__(self):
        self.__balance=1000
b=Bank()
print(b.__balance)

#using Name mangling

class Bank:
    def __init__(self):
        self.__balance=1000
b=Bank()
print(b._Bank__balance)     #name mangling


#using getter setters
#getter help to get the data of private field
#setter help to set the data of private field

class Employee:
    def __init__(self):
        self.__Salary=10000
    def set_salary(self,amount):
        if amount>0:
            self.__salary=amount
        else:
            print("invalid salary")
    def get_salary(self):
        return self.__salary
emp=Employee()
emp.set_salary(-4)
print(emp.get_salary())

'''