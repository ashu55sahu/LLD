from NotificationChannel import NotificationChannel

class NotificationService:
    def __init__(self, channel:NotificationChannel):
        self.channel = channel
    def send_notification(self, message):
        self.channel.send(message)
        