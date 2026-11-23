"""Factory Design Pattern
The Factory Pattern creates objects without forcing the caller to know which exact class is instantiated.
"""
class Pizza:
    def prepare(self):
        print("Pizza is preparing..")

class Burger:
    def prepare(self):
        print("Burger is preparing..")

class Pasta:
    def prepare(self):
        print("Pasta is preparing..")

class Food_Factory:
    @staticmethod
    def create_obj(food_type:str):
        if food_type=='Pizza':
            return Pizza()
        elif food_type=='Burger':
            return Burger()
        elif food_type=='Pasta':
            return Pasta()
        else:
            raise ValueError(f"Invalid food type:{food_type}")

class ReastrauntService:
    def start_food(self,food_type:str):
        food=Food_Factory.create_obj(food_type)
        food.prepare()
rs = ReastrauntService()
rs.start_food('Burger')