class Animal:
    def __init__(self,name):
        self.name=name

    def move(self):
        print(f"{self.name} harakatlanish")


class Bird(Animal):
    def move(self):
        print(f"{self.name} uchib harakatlanadi.")


class Fish(Animal):
    def move(self):
        print(f"{self.name} suzib harakatlanadi.")


a1 = Bird("Qarg'a")
a2 = Fish("Baliq")

a1.move()
a2.move()
