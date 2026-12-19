#Encapsulation is the process of binding data (variables) and methods (functions) together.and
#  into a single unit (class) and restricting direct access to some data.

#In simple words:

#Encapsulation = Data Hiding + Data Protection


#Without encapsulation



class Student:
    def __init__(self):
        self.marks = 80
s = Student()
print(s.marks)
s.marks = -50   # Anyone can change it
print(s.marks)



# With encapsulation


class Student:
    def __init__(self):
        self.__marks = 80   # Private variable

    def set_marks(self, marks):
        if marks >= 0:
            self.__marks = marks
        else:
            print("Marks cannot be negative")

    def get_marks(self):
        return self.__marks


s = Student()

s.set_marks(90)
print(s.get_marks())

s.set_marks(-50)
print(s.get_marks())