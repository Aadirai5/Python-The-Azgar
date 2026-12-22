#3. Multilevel Inheritance
#A class inherits from a class that already inherited from another class.

class Grandfather:
    def land(self):
        print("100 Acres Land")

class Father(Grandfather):
    def house(self):
        print("Big House")

class Son(Father):
    def bike(self):
        print("Sports Bike")

obj = Son()

obj.land()
obj.house()
obj.bike()