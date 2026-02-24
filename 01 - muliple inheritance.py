class Prey:
    def flee(self):
        print("This animal is fleeing")

class Predator:
    def hunt(self):
        print("this animal is hunting")



# child classes
class Rabbit(Prey):
    pass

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