class Person:
    def __init__(self,name,national_id):
        self.name=name
        self.__national_id=national_id

    @property
    def national_id(self):
        return self.__national_id

    def check_id(self):
        if len(str(self.__national_id))==9 and str(self.__national_id).isdigit():
            return True
        return False


class Student(Person):
    def show_info(self):
        if self.check_id():
            print(f"Student:{self.name}, ID: {self.national_id} Tog'ri")
        else:
            print(f"Student: {self.name}, Notog'ri ID")


class Teacher(Person):
    def show_info(self):
        if self.check_id():
            print(f"Teacher: {self.name}, ID: {self.national_id}Tog'ri")
        else:
            print(f"Teacher: {self.name},Notog'ri ID")


s1=Student("Aziz","123456789")
t1=Teacher("Dilshod","12AB56789")

s1.show_info()
t1.show_info()
