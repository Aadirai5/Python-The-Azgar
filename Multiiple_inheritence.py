#2. Multiple Inheritance
#One child class inherits from multiple parent classes.



class Father:
    def father_property(self):
        print("Father's Property")

class Mother:
    def mother_property(self):
        print("Mother's Property")

class Child(Father, Mother):
    def own_property(self):
        print("Child's Property")

obj = Child()

obj.father_property()
obj.mother_property()
obj.own_property()