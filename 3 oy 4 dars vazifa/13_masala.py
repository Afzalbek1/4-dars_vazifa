class Transport:
    def __init__(self,capacity):
        self.__capacity=capacity

    @property
    def capacity(self):
        return self.__capacity


class Bus(Transport):
    def show_capacity(self):
        print(f"Avtobus sig'imi: {self.capacity} yo'lovchi")


class Plane(Transport):
    def show_capacity(self):
        print(f"Samolyot sig'imi: {self.capacity} yolovchi.")

b1=Bus(50)
p1=Plane(180)

b1.show_capacity()
p1.show_capacity()
