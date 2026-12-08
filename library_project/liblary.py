class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        return self.books

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.status == "Доступна":
                    book.status = "Выдана"
                    return True
                else:
                    return False

        return False

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.status == "Выдана":
                    book.status = "Доступна"
                    return True
                else:
                    return False

        return False