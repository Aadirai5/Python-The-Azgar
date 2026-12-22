#Inheritance is an OOP concept where one class acquires the properties and methods of another class.

#1. Single Inheritance
#One child class inherits from one parent class.

class Parent:
    def father(self):
        print("I am the father")

class Child(Parent):
    def son(self):
        print("I am the son")

obj = Child()

obj.father()
obj.son()
