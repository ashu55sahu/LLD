from abc import ABC, abstractmethod
from smsService import smsService
from emailservice import emailService

class NotificationService(ABC):

    def __init__(self):
        self.sms_service = smsService() #Tightly coupled
        self.email_service = emailService()
    def send_sms(self,msg):
        self.sms_service.send_sms(msg)
    def send_email(self,msg):
        self.email_service.send_email(msg)

ns = NotificationService()
ns.send_email("hello world")
ns.send_sms("heeyy")