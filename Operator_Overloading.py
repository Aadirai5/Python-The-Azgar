class Student:

    def __init__(self, marks):
        self.marks = marks

    def __gt__(self, other):
        return self.marks > other.marks

s1 = Student(90)
s2 = Student(80)

print(s1 > s2)


"""Common Operator Overloading Methods
Operator	Magic Method

+  	 __add__()
-	 __sub__()
*	 __mul__()
/	 __truediv__()
==	 __eq__()
>	 __gt__()
<	 __lt__()"""