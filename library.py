class Book:     #klasa ksiazki
    def __init__(self, title, author, year): #konstruktor klasy ksiazki, nadaje podstawowe atrybuty
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def borrow_book(self):  #metoda pozyczenia ksiazki, sprawdza ona czy ksiazka jest dostepna i zmienia jej stan
        if self.is_available:
            self.is_available = False
            return f"{self.title} zostala wypozyczona."
        return f"{self.title} zostala juz wczesniej wypozyczona."

    def return_book(self): #metoda oddania ksiazki, zmienia stan ksiazki na dostepna
        self.is_available = True
        return f"{self.title} zostala oddana."


class Library:  #klasa kolekcji ksiazek
    def __init__(self):  #konstruktor tworzy pusta liste ksiazek
        self.books = []

    def add_book(self, book): #metoda dodaje do listy books ksiazke
        self.books.append(book)
        return f"{book.title} zostala dodana do biblioteki."

    def list_books(self): #metoda ktora sluzy do wyswietlenia listy ksiazek, sprawdza ona czy istnieja ksiazki w liscie, nastepnie sprawdza ich dostepnosc i tworzy stringa z informcja
        if not self.books:
            return "Brak ksiazek w bibliotece."
        info = "Lista ksiazek:\n"
        for book in self.books:
            status = "dostepna" if book.is_available else "wypozyczona"
            info += f"- {book.title} ({book.author}, {book.year}) - {status}\n"
        return info.strip()

    def borrow_book(self, title): #metoda pozyczenia ksiazki iteruje ona po liscie i zwraca metode z book pozyczenia
        for book in self.books:
            if book.title.lower() == title.lower():
                return book.borrow_book()
        return f"Nie znalezionio ksiazki o tytule {title}"

    def return_book(self, title): #metoda oddania ksiazki, dziala podobnie jak borrow_book
        for book in self.books:
            if book.title.lower() == title.lower():
                return book.return_book()
        return f"Nie znalezionio ksiazki o tytule {title}"
