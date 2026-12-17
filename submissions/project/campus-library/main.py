from book import Book
from ebook import EBook
from library import Library

lib = Library("City Library")
b1 = Book("Fluent Python", "Luciano Ramalho", 2)
b2 = Book("Automate the Boring Stuff", "Al Sweigart", 1)
b3 = EBook("Python Tricks", "Dan Bader", 5)

lib.add(b1)
lib.add(b2)
lib.add(b3)

print(len(lib))
print(b1 in lib)
print(Book("Unknown", "Someone") in lib)
for item in lib:
    print(item)
print(repr(b1))
print(b1 == Book.from_line("Fluent Python;Luciano Ramalho;2"))
