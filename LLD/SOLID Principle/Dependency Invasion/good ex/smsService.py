from NotificationChannel import NotificationChannel

class smsService(NotificationChannel):
    def send(self, message):
        print(f"Sending SMS: {message}")