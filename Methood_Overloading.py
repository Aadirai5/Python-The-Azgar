class Calculator:

    def add(self, a, b, c=0):
        print(a + b + c)

obj = Calculator()

obj.add(10, 20)
obj.add(10, 20, 30)


class demo:
    def add(self, a, b):
        print(a+b)
    def add(self, a,b,c):
        print(a+b+c)

obj = demo()
obj.add(10,20,30,)


class Student:
    def __init__(self, name):
        self.name = name

def greet(self):
    print(f"Hello, I am {self.name}")

# Monkey Patch
Student.greet = greet

s = Student("Aadi")
s.greet()