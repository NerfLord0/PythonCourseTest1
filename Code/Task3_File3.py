from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using UPI")


class CreditCard(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using Credit Card")


def process_payment(payment_method, amount):
    payment_method.pay(amount)


upi = UPI()
credit_card = CreditCard()

process_payment(upi, 1000)
process_payment(credit_card, 2500)

p = Payment()  