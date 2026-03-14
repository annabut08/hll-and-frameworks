class Book:
    def __init__(self, name, author, year):
        self.name = name
        self.author = author
        self.year = year

    def display_info(self):
        print(f"{self.name}, {self.author}, {self.year}")


my_book = Book(name="Триста поезій", author="Ліна Костенко", year=2022)
my_book2 = Book(name="The Secret History", author=" Donna Tartt", year=1993)

my_book.display_info()
my_book2.display_info()
