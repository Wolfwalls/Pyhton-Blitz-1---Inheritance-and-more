class Animal:
    def __init__(self):
        self.is_alive = True

    def eat(self):
        print(f"This animal is eating")
    
    def sleep(self):
        print(f"This animal is sleeping")


class Prey(Animal):
    def flee(self):
        print("This animal is fleeing")

class Predator(Animal):
    def hunt(self):
        print("this animal is hunting")



# child classes
class Rabbit(Prey):
    def speak(self):
        print("This animal made greg noises")

class Hawk(Predator):
    pass

class Fish(Prey,Predator):
    pass


rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

hawk.hunt()
rabbit.flee()
fish.hunt()
fish.flee()

rabbit.eat()