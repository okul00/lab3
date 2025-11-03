from library import Library
from library import Book
#import z pliku library.py klas ksiazki i biblioteki

def main():

    lib = Library()  #inicjalizacja listy i dodanie do niej podstawowych ksiazek
    initial_books = [
        Book("Hobbit", "J.R.R. Tolkien", 1937),
        Book("1984", "George Orwell", 1949),
        Book("Duma i uprzedzenie", "Jane Austen", 1813),
        Book("Mistrz i Małgorzata", "Michaił Bułhakow", 1967),
        Book("Zbrodnia i kara", "Fiodor Dostojewski", 1866)
    ]

    for book in initial_books:
        print(lib.add_book(book))


    print("---Witamy w bibliotece---\n")

    while(True): #petla ktora ciagle dziala, chyba ze wystapi break

        print("Wybierz opcje aby kontynuowac:\n")
        print("1 - Wyswietl liste ksiazek")
        print("2 - Dodaj ksiazke")
        print("3 - Wypozycz ksiazke")
        print("4 - Zwroc ksiazke")
        print("0 - Wyjdz")

        choice = input("Wybor : ").strip()  #na podstawie wyboru uzytkownika program moze wyswietlic dodac itp.

        if choice == "1":
            print("\n" + lib.list_books())

        elif choice =="2":
            title = input("Podaj tytut: ").strip()
            author = input("Podaj autora: ").strip()
            year = input("Podaj rok wydania: ").strip()

            book = Book(title, author, int(year))
            print(lib.add_book(book))

        elif choice =='3':
            title = input("Podaj tytul ksiazki do wpozyczenia: ").strip()
            print(lib.borrow_book(title))

        elif choice =='4':
            title = input("Podaj tytul ksiazki do zwrocenia: ").strip()
            print(lib.return_book(title))

        elif choice =='0':
            print("Zamykanie...")
            break
        else: print("Zly wybor, sprobuj ponownie.")


if __name__ == "__main__":
    main()