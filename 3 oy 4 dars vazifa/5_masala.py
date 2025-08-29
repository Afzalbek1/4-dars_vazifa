class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.__balance=balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self,amount):
        if amount>=0:
            self.__balance=amount
        else:
            print("Balans manfiy bolishi mumkin emas")

    @balance.deleter
    def balance(self):
        print("Balans o'chirildi")
        del self.__balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"{amount} som qoshildi Yangi balans: {self.__balance}")
        else:
            print("Noto'g'ri summa!")

    def withdraw(self,amount):
        if 0<amount<=self.__balance:
            self.__balance-=amount
            print(f"{amount} som yechildi Yangi balans: {self.__balance}")
        else:
            print("Yetarli mablag yo'q yoki noto'gri summa")
a=BankAccount("Ali",1000)

print(a.balance)
a.deposit(500)
a.withdraw(300)

a.balance=2000
print(a.balance)

del a.balance