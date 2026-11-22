from abc import ABC ,abstractmethod

class workable(ABC):
    @abstractmethod
    def work(self):
        pass

class eatable(ABC):
    @abstractmethod
    def eat(self):
        pass
class Robot(workable):
    def work(self):
        print("Robot is working")
class worker(workable, eatable):
    def work(self):
        print("Worker is working")
    def eat(self):
            print("Worker is eating")
rb = Robot()
rb.work()
wr=worker()
wr.eat()
wr.work()
