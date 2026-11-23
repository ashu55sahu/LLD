"""Observer Design Pattern is a behavioral pattern that creates a one-to-many relationship between a subject and its observers. 
When the subject's state changes, all dependent observers are notified and updated automatically, ensuring synchronized communication.

Enables automatic updates to multiple objects when one object changes, useful for event-driven or publish-subscribe systems.
Promotes loose coupling between the subject and its observers, improving flexibility and maintainability.
Example: A YouTube channel (Subject) notifies all its subscribers (Observers) whenever a new video is uploaded.
"""

from abc import ABC,abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, new_temp):
        pass

class TVDisplay(Observer):
    def update(self, new_temp):
        print(f'TV Display Temprature : {new_temp}')

class PhoneDisplay(Observer):
    def update(self,new_temp):
        print(f'Phone Display Temprature : {new_temp}')

class WeatherStation:
    def __init__(self):
        self._temp=0
        self._observers: list[Observer] = []

    def update_temp(self,new_temp):
        self._temp = new_temp
        self.notify_observers()

    def notify_observers(self):
        for observer in self._observers:
            observer.update(self._temp)

    def add_observer(self, new_obs: Observer):
        self._observers.append(new_obs)
    def remove_observer(self, obs: Observer):
            self._observers.remove(obs)
def main():
    ws = WeatherStation()
    phone_display = PhoneDisplay()
    ws.add_observer(phone_display)
    ws.update_temp(30)
    tv_display = TVDisplay()
    ws.add_observer(tv_display)
    ws.update_temp(35)
    ws.remove_observer(phone_display)
    ws.update_temp(40)
main()