class Device:
    def __init__(self,serial_number):
        self.__serial_number=serial_number

    def get_serial_number(self):
        return self.__serial_number

class Laptop(Device):
    def show_info(self):
        print(f"Laptop Serial Number: {self.get_serial_number()}")


class Tablet(Device):
    def show_info(self):
        print(f"Tablet Serial Number: {self.get_serial_number()}")

l1=Laptop("LAP123456")
t1=Tablet("TAB987654")

l1.show_info()
t1.show_info()
