"""Open-Closed Principle (OCP)

Definition: Software entities (classes, modules, functions) should be open for extension
but closed for modification.

Simple terms:
- Open for extension = You can add new features easily
- Closed for modification = Don’t change existing working code

Example: Adding new payment methods (Credit Card, UPI, PayPal) without modifying the
existing payment processing code.
"""

from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int):
        pass

class Credit_Payment(PaymentMethod):
    def pay(self, amount:int)-> None:
        print(f"Processing credit card payment of {amount}")
class UPI_Payment(PaymentMethod):
    def pay(self, amount:int)->None:
        print(f"Payment through UPI of {amount}")

class Payment_processor:
    def Process_Method(self, payment_method:PaymentMethod, amount:int):
        payment_method.pay(amount)

credit_obj = Credit_Payment()
upi_obj  = UPI_Payment()
procces_ob = Payment_processor()
procces_ob.Process_Method(credit_obj, 100)
procces_ob.Process_Method(upi_obj, 200)
