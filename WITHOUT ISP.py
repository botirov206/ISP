from abc import ABC, abstractmethod

# One huge interface with everything
class Worker(ABC):
    @abstractmethod
    def work(self):
        pass
    
    @abstractmethod
    def eat(self):
        pass
    
    @abstractmethod
    def sleep(self):
        pass
    
    @abstractmethod
    def take_break(self):
        pass


# Human needs all methods → OK
class Human(Worker):
    def work(self):
        print("Human is working")

    def eat(self):
        print("Human is eating lunch")

    def sleep(self):
        print("Human is sleeping at night")

    def take_break(self):
        print("Human drinks coffee")


# Robot does NOT eat or sleep → forced to write empty methods!
class Robot(Worker):
    def work(self):
        print("Robot working 24/7")

    def eat(self):        # ← useless!
        pass              # does nothing

    def sleep(self):      # ← useless!
        pass              # does nothing

    def take_break(self): # ← useless!
        pass