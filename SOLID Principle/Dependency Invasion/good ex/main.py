"""Dependency Inversion Principle (DIP)

Definition: High-level modules (business logic) should not depend directly on
low-level modules (specific implementations). Both should depend on abstractions
(interfaces).

Simple terms:
- High-level = Main business logic (what your app does)
- Low-level = Specific implementations (database, email, etc.)
- Abstraction = Interface/contract between them
"""

from NotificationService import NotificationService
from smsService import smsService
from emailservice import EmailService


sms_ch = smsService()
em_ch = EmailService()
ns = NotificationService(sms_ch)
em = NotificationService(em_ch)
ns.send_notification('heyyy')
em.send_notification('heyyy')
