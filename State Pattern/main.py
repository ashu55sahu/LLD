from abc import ABC , abstractmethod
class VendingMachineState(ABC):
    @abstractmethod
    def handle(self):
        pass
class ReadyState(VendingMachineState):
    def handle(self):
        print("Please Select Product.")
class ProductSelected(VendingMachineState):
    def handle(self):
        print("Product Selected. Please Pay the Amount.")
class PaymentProcessing(VendingMachineState):
    def handle(self):
        print("Payment under processing,pls wait")
class PaymentSuccess(VendingMachineState):
    def handle(self):
        print("Payment Success. Please Collect the Product.")

class VendingMachineContext:
    def __init__(self):
        self._state=ReadyState()

    def set_state(self, new_state:VendingMachineState):
        self._state=new_state

    def request_state(self):
        self._state.handle()

context = VendingMachineContext()
context.request_state()
context.set_state(ProductSelected())
context.request_state()
context.set_state(PaymentProcessing())
context.request_state()
context.set_state(PaymentSuccess())
context.request_state()