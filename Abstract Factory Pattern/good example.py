"""Abstract Factory Design Pattern
An Abstract Factory creates related families of objects without exposing their concrete classes.

It differs from a normal Factory:

Factory: Chooses one object based on a value.
Abstract Factory: Chooses a family of compatible objects.
"""
from abc import ABC, abstractmethod

class Starter(ABC):
    @abstractmethod
    def prepare(self):
        pass
class MainCourse(ABC):
    @abstractmethod
    def prepare(self):
        pass
class Dessert(ABC):
    @abstractmethod
    def prepare(self):
        pass

class Kabab(Starter):
    def prepare(self):
        print("Preparing Kabab")
class ButterChicken(MainCourse):
    def prepare(self):
        print("Preparing Butter Chicken")
class Gulabjamun(Dessert):
    def prepare(self):
        print("Preparing Gulabjamun")
#SouthIndian Dish
class Vada(Starter):
    def prepare(self):
        print("Preparing Vada")
class Dosa(MainCourse):
    def prepare(self):
        print("Preparing Dosa")
class Payasam(Dessert):
    def prepare(self):
        print("Preparing Payasam")

#chinese dish
class VegLolipop(Starter):
    def prepare(self):
        print("Preparing VegLolipop")
class FriedRice(MainCourse):
    def prepare(self):
        print("Preparing Fried Rice")
class Cookies(Dessert):
    def prepare(self):
        print("Preparing Cookies")

class MealFactory(ABC):
    @abstractmethod
    def create_Starter(self):
        pass

    @abstractmethod
    def create_MainCourse(self):
        pass

    @abstractmethod
    def create_Dessert(self):
        pass
class NorthIndianCuisine(MealFactory):
    def create_Starter(self):
        return Kabab()
    def create_MainCourse(self):
        return ButterChicken()
    def create_Dessert(self):
        return Gulabjamun()
class SouthIndianCuisine(MealFactory):
    def create_Starter(self):
        return Vada()
    def create_MainCourse(self):    
        return Dosa()
    def create_Dessert(self):
        return Payasam()

class RestaurantService:
    def __init__(self, meal_factory: MealFactory):
        self.meal_factory = meal_factory

    def create_meal(self):
        starter = self.meal_factory.create_Starter()
        main_course = self.meal_factory.create_MainCourse()
        dessert = self.meal_factory.create_Dessert()

        starter.prepare()
        main_course.prepare()
        dessert.prepare()
    def change_meal(self, meal_factory: MealFactory):
        self.meal_factory = meal_factory
rest_service = RestaurantService(NorthIndianCuisine())
rest_service.create_meal()
rest_service.change_meal(SouthIndianCuisine())
rest_service.create_meal()