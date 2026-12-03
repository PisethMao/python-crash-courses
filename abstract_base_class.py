from abc import ABC, abstractmethod
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass
class CardPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"Card payment: ${amount:.2f}")
class QRPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"QR payment: ${amount:.2f}")
class CashPayment(PaymentMethod):
    pass
def checkout(payment: PaymentMethod, amount: float):
    payment.pay(amount)
# ayment = PaymentMethod()
cash = CashPayment()
checkout(CardPayment(), 100)
checkout(QRPayment(), 200)