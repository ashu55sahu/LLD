from abc import ABC, abstractmethod


# 1. Base Component Interface
class Beverage(ABC):
    @abstractmethod
    def cost(self) -> int:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass


# 2. Concrete Component
class Coffee(Beverage):
    def cost(self) -> int:
        return 10

    def get_description(self) -> str:
        return "plain coffee"


# 3. Base Decorator (Inherits from Beverage, NOT Coffee)
class AddOnDecorator(Beverage, ABC):
    def __init__(self, beverage: Beverage):
        self._beverage = beverage


# 4. Concrete Decorators
class MilkDecorator(AddOnDecorator):
    def cost(self) -> int:
        return self._beverage.cost() + 10

    def get_description(self) -> str:
        return self._beverage.get_description() + " with milk"


class CreamDecorator(AddOnDecorator):
    def cost(self) -> int:
        return self._beverage.cost() + 10

    def get_description(self) -> str:
        return self._beverage.get_description() + " with cream"


# Usage
if __name__ == "__main__":
    order: Beverage = Coffee()
    print(order.get_description(), "->", order.cost())  # plain coffee -> 10

    order = MilkDecorator(order)
    print(order.get_description(), "->", order.cost())  # plain coffee with milk -> 20

    order = CreamDecorator(order)
    print(order.get_description(), "->", order.cost())  # plain coffee with milk with cream -> 30