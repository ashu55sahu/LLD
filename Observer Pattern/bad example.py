class PhoneDisplay:
    def update(self,new_text):
        print(f'Phone Display Temprature : {new_text}')
class TVDisplay:
    def update(self,new_text):
        print(f'TV Display Temprature : {new_text}')
class WeatherStation:
    def __init__(self):
        self._temp=0
        self._phone_display = PhoneDisplay()
        self._tv_display = TVDisplay()

    def update_temprature(self,new_temp):
        self._temp=new_temp
        self.notify_displays()

    def notify_displays(self):
        self._phone_display.update(self._temp)
        self._tv_display.update(self._temp)
ws= WeatherStation()
ws.update_temprature(30)