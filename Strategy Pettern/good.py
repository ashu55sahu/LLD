from abc import ABC ,abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def calculate_discount(self):
        pass

class DiwaliStrategy(DiscountStrategy):
    def calculate_discount(self):
        print("Diwali discount applied of 20%")

class FirstOrderStrategy(DiscountStrategy):
    def calculate_discount(self):
        print("First Order discount applied of 10%")

class MonsoonStrategy(DiscountStrategy):
    def calculate_discount(self):
        print("Monsoon discount applied of 15%")

class DiscountService:
    def __init__(self,strategy:DiscountStrategy):
        self._strategy = strategy

    def process(self):
        self._strategy.calculate_discount()
    def set_strategy(self,new_strategy:DiscountStrategy):
        self._strategy=new_strategy

fo = FirstOrderStrategy()
discount_service = DiscountService(fo)

discount_service.set_strategy(DiwaliStrategy())
discount_service.process()