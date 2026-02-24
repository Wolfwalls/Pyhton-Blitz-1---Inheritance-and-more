class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

# parent classes:


class Prey(Animal):
    def flee(self):
        print("This animal is fleeing")


class Predator(Animal):
    def hunt(self):
        print("This animal is hunting")


# child classes:
class Rabbit(Prey):
    pass


class Hawk(Predator):
    def __init__(self,wingspan):
        super().__init__("Fred the Hawk") # call parent constructor
        self.wingspan = wingspan


class Fish(Prey, Predator):  # Multiple Inheritance!
    def __init__(self,species, name):
        #Animal constructor is automatically called
        self.species = species
        self.name = name


rabbit = Rabbit("Bugs Bunny")
hawk = Hawk(10, "America")
fish = Fish("feeder fish", "1000 fish")

hawk.hunt()
rabbit.flee()
fish.hunt()
fish.flee()

# access methods from 2 levels back:
rabbit.eat()
hawk.sleep()
 