# CLASS
# A class is a blueprint or temaplate which is used to create object.

# OBJECT
# A object is the instance of the class.



class Student:
    def __init__(self,name):
        self.name = name
    
a= Student("aadi")
print(a.name)





class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello,", self.name)

s1 = Student("Alice")
s2 = Student("Bob")

s1.greet()
s2.greet()


