class Library:
    def __init__(self):
        self.__books=[]

    def add_book(self,book):
        self.__books.append(book)
        print(f"'{book}' kitobi qoshildi")

    def remove_book(self, book):
        if book in self.__books:
            self.__books.remove(book)
            print(f"'{book}' kitobi o'chirildi.")
        else:
            print(f"'{book}' kitobi topilmadi!")

    def show_books(self):
        if self.__books:
            print("Kutubxonadagi kitoblar:")
            for b in self.__books:
                print("-",b)
        else:
            print("Kutubxonada kitob yo'q")

lib=Library()

lib.add_book("Python Asoslari")
lib.add_book("C dasturlash")
lib.show_books()

lib.remove_book("C dasturlash")
lib.show_books()

lib.remove_book("Java")
