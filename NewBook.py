library = []

while True:
    print("Выберите операцию:")
    print("1. Добавить книгу")
    print("2. Удалить книгу")
    print("3. Найти книгу")
    print("4. Просмотреть все книги")
    print("5. Редактировать книгу")
    print("6. Сортировать книги")
    print("7. Выход")

    try:
        choice = int(input("Введите номер операции: "))
    except ValueError:
        print("Некорректный ввод. Пожалуйста, введите число.")
        continue

    match choice:
        case 1:
            title = input("Введите название книги: ")
            author = input("Введите автора книги: ")
            if not title or not author:
                print("Некорректный ввод. Пожалуйста, введите название и автора книги.")
                continue
            library.append({"title": title, "author": author})
            print("Книга добавлена успешно!")
        case 2:
            title = input("Введите название книги для удаления: ")
            for book in library:
                if book["title"] == title:
                    library.remove(book)
                    print("Книга удалена успешно!")
                    break
            else:
                print("Книга не найдена.")
        case 3:
            title = input("Введите название книги для поиска: ")
            for book in library:
                if book["title"] == title:
                    print(f"Книга найдена: {book['title']} - {book['author']}")
                    break
            else:
                print("Книга не найдена.")
        case 4:
            if not library:
                print("Библиотека пуста.")
            else:
                for book in library:
                    print(f"{book['title']} - {book['author']}")
        case 5:
            title = input("Введите название книги для редактирования: ")
            for book in library:
                if book["title"] == title:
                    new_title = input("Введите новое название книги: ")
                    new_author = input("Введите нового автора книги: ")
                    if not new_title or not new_author:
                        print("Некорректный ввод. Пожалуйста, введите новое название и автора книги.")
                        continue
                    book["title"] = new_title
                    book["author"] = new_author
                    print("Книга отредактирована успешно!")
                    break
            else:
                print("Книга не найдена.")
        case 6:
            library.sort(key=lambda x: x["title"])
            print("Книги отсортированы по названию.")
        case 7:
            print("До свидания!")
            break
        case _:
            print("Некорректный ввод. Пожалуйста, введите число от 1 до 7.")