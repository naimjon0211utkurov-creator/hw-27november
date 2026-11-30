class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    # Вызывается при print(book)
    def __str__(self):
        return f"{self.title} — {self.pages} страниц"

    # Вызывается при len(book)
    def __len__(self):
        return self.pages

    # Вызывается при book1 == book2
    def __eq__(self, other):
        return self.pages == other.pages

    # Вызывается при book1 + book2
    def __add__(self, other):
        return Book(
            self.title + " + " + other.title,
            self.pages + other.pages
        )


# Создаём книги
book1 = Book("Harry Potter", 300)
book2 = Book("Python", 200)
book3 = Book("Another Book", 300)

# Проверяем методы
print(book1)

print(len(book1))

print(book1 == book3)

book4 = book1 + book2
print(book4)