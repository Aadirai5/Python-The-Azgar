#5. Hybrid Inheritance
#A combination of two or more inheritance types.



class Grandparent:
    def grandparent(self):
        print("Grandparent")

class Father(Grandparent):
    def father(self):
        print("Father")

class Mother:
    def mother(self):
        print("Mother")

class Child(Father, Mother):
    def child(self):
        print("Child")

obj = Child()

obj.grandparent()
obj.father()
obj.mother()
obj.child()