#NorthIndian dish

class Kabab:
    def prepare(self):
        print("Preparing Kabab")
class ButterChicken:
    def prepare(self):
        print("Preparing Butter Chicken")
class Gulabjamun:
    def prepare(self):
        print("Preparing Gulabjamun")
#SouthIndian Dish
class Vada:
    def prepare(self):
        print("Preparing Vada")
class Dosa:
    def prepare(self):
        print("Preparing Dosa")
class Payasam:
    def prepare(self):
        print("Preparing Payasam")

#chinese dish
class VegLolipop:
    def prepare(self):
        print("Preparing VegLolipop")
class FriedRice:
    def prepare(self):
        print("Preparing Fried Rice")
class Cookies:
    def prepare(self):
        print("Preparing Cookies")

class RestrurantService:
    def create_meal(self,Food_type:str):
        if Food_type=="Indian":
            starter = Kabab()
            main_course = ButterChicken()   
            dessert = Gulabjamun()

        elif Food_type=="SouthIndian":
            starter = Vada()
            main_course = Dosa()
            dessert = Payasam()
        elif Food_type=="Chinese":
            starter = VegLolipop()
            main_course = FriedRice()
            dessert = Cookies()
        else:
            return None
        starter.prepare()
        main_course.prepare()
        dessert.prepare()
rest_service = RestrurantService()
rest_service.create_meal("Indian")