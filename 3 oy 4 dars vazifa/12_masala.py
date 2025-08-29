class LibraryItem:
    def __init__(self,item_id):
        self.__id=item_id

    def check_id(self):
        return self.__id.isdigit()

    @property
    def item_id(self):
        return self.__id


class Book(LibraryItem):
    def show_info(self):
        if self.check_id():
            print(f"Book ID: {self.item_id} To'gri")
        else:
            print(f"Book ID noto'gri!")


class DVD(LibraryItem):
    def show_info(self):
        if self.check_id():
            print(f"DVD ID: {self.item_id} To'g'ri")
        else:
            print(f"DVD ID notog'ri!")

b1=Book("12345")
d1=DVD("12AB")

b1.show_info()
d1.show_info()

