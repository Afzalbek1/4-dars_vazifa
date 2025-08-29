class Transport:
    def __init__(self,name):
        self.name=name

    def capacity(self):
        print(f"{self.name} transportining sig'imi")


class Bus(Transport):
    def capacity(self):
        print(f"{self.name} avtobusida 50 odam siga'di.")


class Train(Transport):
    def capacity(self):
        print(f"{self.name} poyezda 300 odam sig'adi.")


t1=Bus("Mercedes")
t2=Train("Afrosiyob")

t1.capacity()
t2.capacity()
