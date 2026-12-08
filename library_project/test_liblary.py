from book import Book
from library_project.liblary import Library


def test_add_book():
    library = Library()
    book = Book("Harry Potter", "J.K. Rowling", 1997)

    library.add_book(book)

    assert len(library.books) == 1


