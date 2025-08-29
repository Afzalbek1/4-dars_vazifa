class Person:
    def __init__(self,name,age):
        self.name=name
        self.__age=age

    @property
    def age(self):
        return self.__age

    def set_age(self, new_age,password):
        if password=="1234":
            if new_age>=0:
                self.__age=new_age
                print(f"Yosh yangilandi: {self.__age}")
            else:
                print("Yosh manfiy bolishi mumkin emas")
        else:
            print("Notog'ri parol!")

p1=Person("Aziz",20)

print(p1.age)

p1.set_age(25,"0000")
p1.set_age(-5,"1234")
p1.set_age(25,"1234")

print(p1.age)
