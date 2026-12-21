#4. Hierarchical Inheritance
#Multiple child classes inherit from the same parent class.



class Parent:
    def family_name(self):
        print("Rai Family")

class Son(Parent):
    def son_name(self):
        print("Aadi Rai")

class Daughter(Parent):
    def daughter_name(self):
        print("Anushka Rai")

s = Son()
d = Daughter()

s.family_name()
s.son_name()

d.family_name()
d.daughter_name()