def book_list_view(library):
    if not library:
        print("В библиотеке нет книг.")
        return

    print("Список книг в библиотеке:")

    for book in library:
        print(book)


def add_book(library, title, author, year):
    book = library.get(title)

    if book is None:
        library[title] = {
            "author": author,
            "year": year,
            "available": None
        }
        print(f'Книга "{title}" успешно добавлена.')
        return

    answer = input(
        f'Книга "{title}" уже существует. Обновить информацию? (да/нет): '
    )

    if answer.lower().strip() != "да":
        print("Обновление отменено.")
        return

    book["author"] = author
    book["year"] = year
    print(f'Информация о книге "{title}" успешно обновлена.')


def remove_book(title):
    if title in library:
        del library[title]
        print(f"Книга \"{title}\" успешно удалена.")
    else:
        print(f"Книга \"{title}\" не найдена.")


def issue_book(title):
    if title not in library:
        print(f"Книга \"{title}\" не найдена в библиотеке.")
        return

    if library[title]["available"] is False:
        print(f"Книга \"{title}\" уже выдана")
        return

    library[title]["available"] = False
    print(f"Книга \"{title}\" успешно выдана")


def return_book(title):
    if title not in library:
        print(f"Книга \"{title}\" не найдена в библиотеке.")
        return

    if library[title]["available"] is True:
        print(f"Книга \"{title}\" уже в библиотеке")
        return

    library[title]["available"] = False
    print(f"Книга \"{title}\" успешно возвращена")


def find_book(title):
    if title in library:
        print(f"Название: {title}")
        print(f"Автор: {library[title]['author']}")
        print(f"Год издания: {library[title]['year']}")
        print(f"Наличие: {library[title]['available']}")
    else:
        print(f"Книга \"{title}\" не найдена в библиотеке.")


library = {
    "Мастер и Маргарита": {
        "author": "Михаил Булгаков",
        "year": 1967,
        "available": True
    },
    "Преступление и наказание": {
        "author": "Фёдор Достоевский",
        "year": 1866,
        "available": True
    },
    "Война и мир": {
        "author": "Лев Толстой",
        "year": 1869,
        "available": True
    }
}

menu = {
    1: ("Показать список книг", book_list_view),
    2: ("Добавить книгу", add_book),
    3: ("Удалить книгу", remove_book),
    4: ("Выдать книгу", issue_book),
    5: ("Вернуть книгу", return_book),
    6: ("Найти книгу", find_book),
    0: ("Выход", None)
}

while True:

    for number, item in menu.items():
        print(f"{number}. {item[0]}")

    try:
        choice = int(input("\nВыберите пункт меню: "))

        if choice not in menu:
            print("Такого пункта меню нет.")
            continue

        elif choice == 0:
            print("Программа завершена.")
            break

        elif choice == 1:
            menu[choice][1](library)

        elif choice == 2:
            title = input("Введите название книги: ")
            author = input("Введите автора: ")
            year = int(input("Введите год издания: "))
            menu[choice][1](title, author, year)

        else:
            title = input("Введите название книги: ")
            menu[choice][1](title)

    except ValueError:
        print("Ошибка! Введите корректное числовое значение.")