class Employee:
    def __init__(self,name):
        self.name=name

    def work(self):
        print(f"{self.name} ishlayapti...")


class Manager(Employee):
    def work(self):
        print(f"{self.name} jamoani boshqaryapti.")


class Developer(Employee):
    def work(self):
        print(f"{self.name} kod yozayapti.")

e1=Manager("Aziz")
e2=Developer("Mohira")

e1.work()
e2.work()
