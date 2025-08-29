class Animal:
    def __init__(self,weight):
        self.__weight=weight

    @property
    def weight(self):
        return self.__weight

    def eat(self,food_weight):
        self.__weight+=food_weight


class Lion(Animal):
    def eat(self,food_weight):
        print(f"Sher {food_weight} kg go'sht yedi")
        super().eat(food_weight)


class Elephant(Animal):
    def eat(self,food_weight):
        print(f"Fil {food_weight} kg o't yedi")
        super().eat(food_weight)

l=Lion(150)
e=Elephant(500)

l.eat(10)
e.eat(50)

print("Sherning vazni:",l.weight)
print("Filning vazni:",e.weight)

