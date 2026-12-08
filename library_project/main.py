from book import Book


from library_project.liblary import Library

library = Library()

while True:
    print("\n===== МОЯ БИБЛИОТЕКА =====")
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Взять книгу")
    print("4. Вернуть книгу")
    print("5. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        title = input("Название книги: ")
        author = input("Автор: ")
        year = int(input("Год выпуска: "))

        book = Book(title, author, year)
        library.add_book(book)

        print("Книга успешно добавлена!")

    elif choice == "2":
        books = library.show_books()

        if len(books) == 0:
            print("Библиотека пуста!")
        else:
            for book in books:
                print(book)

    elif choice == "3":
        title = input("Введите название книги: ")

        if library.borrow_book(title):
            print("Книга выдана!")
        else:
            print("Книга не найдена или уже выдана!")

    elif choice == "4":
        title = input("Введите название книги: ")

        if library.return_book(title):
            print("Книга возвращена!")
        else:
            print("Книга не найдена или не была выдана!")

    elif choice == "5":

        break

    else:
        print("Неправильный выбор!")