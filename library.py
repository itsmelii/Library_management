class Information:
    books = [{"title": "Kafka on the shore", "author": "Haruki Murakami", "year": 2020, "status": "available"},
             {"title": "The plague", "author": "Albert Camus", "year": 1900, "status": "available"},
             {"title": "The setting sun", "author": "Dazai", "year": 1998, "status": "available"},
             {"title": "Sputnik sweatheart", "author": "Haruki Murakami", "year": 2021, "status": "borrowed"}
             ]

    @staticmethod
    def print_books():
        print("\nBOOKS LIST")
        print(f"--" * 30)
        for i, book in enumerate(Information.books, start=1):
            status = "Available" if book["status"] == "available" else "Borrowed"
            print(f"{i} . {book['title']} - {book['author']} - {book['year']} - {status}")
        print(f"--" * 30)

    @staticmethod
    def printed_menu():
        print(f"\nThe main menu")
        print("--")
        print("1. Adding Book")
        print("2. List of Book")
        print("3. Searching Book")
        print("4. Borrowing Book")
        print("5. Returning Book")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            BookManager.add_books()
        elif choice == "2":
            pass
        elif choice == "3":
            BookManager.search_books()


class BookManager:
    # @staticmethod
    # def menu():
    #     Information.printed_menu()
    # @staticmethod
    # def info():
    #     Information.print_books()
    @staticmethod
    def add_books():
        if not Information.books:
            print(f"Library list is empty")
            return
        while True:
            user_add_book = input("Do you want to add book to the library? (y/n): ")
            if user_add_book == "y":
                book_title = input("Enter book name: ")

                if book_title.isdigit():
                    print(f"Enter the valid book title")
                    continue

                if not book_title:
                    print("Book title cannot be empty")
                    continue
                print(f"Book added successfully")
                new_book = {
                    "title": book_title,
                    "author": "Unknown",
                    "year": "Unknown",
                    "status": "available"
                }
                Information.books.append(new_book)
                # BookManager.info()
                Information.print_books()
            elif user_add_book == "n":
                print(f"exiting the menu..")
                break
            else:
                print("Invalid input, Enter y or n")

    @staticmethod
    def search_books():
        if not Information.books:
            print(f"No books available at the moment")
            return
        search_book = input("Enter the book you are looking for : ")
        found = False
        for book in Information.books:
            if search_book in book["title"].lower():
                print(f"Book {book['title']} found successfully")
                found = True
        if not found:
            print(f"Book {search_book} not found")


Information.printed_menu()
BookManager.add_books()
BookManager.search_books()




















