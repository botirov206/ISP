from abc import ABC, abstractmethod

# Tiny focused interfaces
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass

class Sleepable(ABC):
    @abstractmethod
    def sleep(self):
        pass

class Breakable(ABC):
    @abstractmethod
    def take_break(self):
        pass


# Human implements everything it needs
class Human(Workable, Eatable, Sleepable, Breakable):
    def work(self):
        print("Human is working")

    def eat(self):
        print("Human is eating lunch")

    def sleep(self):
        print("Human is sleeping at night")

    def take_break(self):
        print("Human drinks coffee")


# Robot only implements what it actually does!
class Robot(Workable):
    def work(self):
        print("Robot working 24/7")
    # No eat(), sleep(), or take_break() → super clean!