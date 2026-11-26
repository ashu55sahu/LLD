from abc import ABC, abstractmethod

class Beverage(ABC):
    @abstractmethod
    def cost(self):
        pass
    @abstractmethod    
    def get_description(self):
        pass
class Coffee(Beverage):
    def cost(self):
        return 10
    def get_description(self):
        return "Plain Coffee"

class CoffeWithCream(Coffee):
    def cost(self):
        return super().cost() + 10
    def get_description(self):
        return super().get_description() + "with Cream"

class CoffeeCreamSugar(Coffee):
    def cost(self):
        return super().cost() + 20
    def get_description(self):
        return super().get_description() + "with Cream and Sugar"

cof = Coffee()
print(cof.get_description())
print(cof.cost())
cof_crm = CoffeWithCream()
cof_crm_sgr = CoffeeCreamSugar()
print(cof_crm.get_description())
print(cof_crm.cost())
print(cof_crm_sgr.get_description())
print(cof_crm_sgr.cost())