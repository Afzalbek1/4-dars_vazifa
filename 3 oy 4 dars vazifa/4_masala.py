class Media:
    def __init__(self,name):
        self.name=name

    def play(self):
        print(f"{self.name} .......")


class Audio(Media):
    def play(self):
        print(f"{self.name} audiosi eshitilyapti.")


class Video(Media):
    def play(self):
        print(f"{self.name} videosi korsatyapyi")

m1=Audio("Musiqa")
m2=Video("Film")

m1.play()
m2.play()
