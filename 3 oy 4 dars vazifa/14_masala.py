class Payment:
    def __init__(self,amount):
        self.__amount=amount

    @property
    def amount(self):
        return self.__amount


class CashPayment(Payment):
    def confirm(self):
        print(f"Naqd tolov {self.amount} so'm tasdiqlandi")


class CardPayment(Payment):
    def confirm(self):
        print(f"Karta orqali {self.amount} so'm tolov tasdiqlandi.")

c1=CashPayment(50000)
c2=CardPayment(120000)

c1.confirm()
c2.confirm()

