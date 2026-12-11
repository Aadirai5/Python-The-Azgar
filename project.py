from abc import ABC, abstractmethod

# Abstract Class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


# Child Class
class Car(Vehicle):

    def start(self):
        print("Car engine started")


# Child Class
class Bike(Vehicle):

    def start(self):
        print("Bike engine started")


c = Car()
c.start()

b = Bike()
b.start()