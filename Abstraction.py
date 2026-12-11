#Abstraction in Python

#Definition:
#Abstraction is the process of hiding implementation details and showing only the essential features to the user.

#In Python, abstraction is usually achieved using the ABC (Abstract Base Class) module.



from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")

d = Dog()  
d.sound()

from abc import ABC, abstractmethod
class Jungle(ABC):
    @abstractmethod
    def Tiger(self):
        pass

class Zoo(Jungle):
    def lion(self):
        print("Lion Roares")
    
d = Jungle()
d.lion()

from abc import ABC, abstractmethod