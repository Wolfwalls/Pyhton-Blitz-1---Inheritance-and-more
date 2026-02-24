class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")
    
    def sleep(self):
        print(f"{self.name} is sleeping")



animal = Animal("Greg")
animal.eat()
animal.sleep()

#Inheritance - what grandma gave us

class Dog(Animal): #Notice the parenthesis with the parent class passed in - parent class being what we iinherit from
    def speak(self):
        print(f"{self.name} screams WOOF BARK BARK")
    
    def feth(self):
        print(f"{self.name} is fetching everything but the ball")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} says meow")

class Mouse(Animal):
    def speak(self):
        print(f"{self.name} says Glen is the true mickey mouse")

class Fish(Animal):
    def swim(self):
        print(f"{self.name} is swimming")

dog = Dog("Archer")
cat = Cat("Wolfy")
mouse = Mouse("Mickey")

dog.eat()
cat.sleep()
mouse.eat()

dog.speak()
cat.speak()
mouse.speak()


# Inheritance allows a class to reuse code from another class.
# The parent class provides common attributes and methods.
# Child classes inherit them and can also have unique behaviors.
# This helps make your code shorter, easier to maintain, and more flexible.