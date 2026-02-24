#An abstract calss is a class that connot be instantiated on its own.
#You cannot create an object directly from it.
from abc import ABC, abstractmethod
#ABC lets us define an abstract base class
# @abstractmethod - will be a decorator we use to mark specific methods that must be implemeted.

#create an abstract base class by inheriting from ABC

class Vehicle(ABC):
    @abstractmethod
    def go(self):
        pass

    @abstractmethod
    def stop(self):
        #we don't write code for abstract methods
        pass


#can't do this
#vehicle = Vehicle() #cannot instantiate abstract class Vehicle

#we must create child class that impllements thsoe method:
class Car():
    def go(self):
        print("The car is going")

    def stop(self):
        print("The car has stopped")


class Boat(Vehicle):
    def go(self):
        print("The boat is going")

    def stop(self):
        print("The boat has stopped")
    
    def sink(self):
        print("THis boat is going down!")

car = Car()
car.go()
car.stop()

boat = Boat()
boat.go()
boat.stop()

#Abstract ase classes are useful when you want consistency across multiple related classes
#Even if behaviours are different there will be common functionality