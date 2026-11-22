"""Open-Closed Principle (OCP)

Definition: Software entities (classes, modules, functions) should be open for extension
but closed for modification.

This bad example violates OCP because every time we add a new payment method, we must
modify the existing process_payment method with more if/elif conditions.

Simple terms:
- Open for extension = You can add new features easily
- Closed for modification = Don’t change existing working code

Example: Adding new payment methods (Credit Card, UPI, PayPal) without modifying the
existing payment processing code.
"""

from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    def process_payment(self,payment_type: str, amount: int):
        if payment_type == "credit_card":
            print(f"Processing credit card payment of ${amount}...")
        elif payment_type == "paypal":
            print(f"Processing PayPal payment of ${amount}...") 
        elif payment_type == "credit_card":
            print(f"Processing credit card payment of ${amount}...")
pay_object = PaymentProcessor()
pay_object.process_payment("credit_card", 100)
pay_object.process_payment("paypal", 50)
