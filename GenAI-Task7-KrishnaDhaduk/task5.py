from abc import ABC, abstractmethod

class Payment(ABC):

    def __init__(self):
        self.amount = 0

    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCartPayment(Payment):

    def process_payment(self, amount):
        self.amount = amount
        print(f"Credit Cart Payment is {self.amount}")


class UPIPayment(Payment):

    def process_payment(self, amount):
        self.amount = amount
        print(f"UPI Payment is {self.amount}")


cc = CreditCartPayment()
upi = UPIPayment()

cc.process_payment(100)
upi.process_payment(1000)