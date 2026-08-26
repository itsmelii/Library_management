class Information:
    books = [{"title": "Kafka on the shore", "author": "Haruki Murakami", "year": 2002, "status": "Available"},
             {"title": "The Plague", "author": "Albert Camus", "year": 1947, "status": "Available"},
             {"title": "The Setting Sun", "author": "Osamu Dazai", "year": 1947, "status": "Available"},
             {"title": "Me before You", "author": "jojo Moyes", "year": 2012, "status": "Borrowed"},
             {"title": "Normal people", "author": "Sally Rooney", "year": 2018, "status": "Available"},
             {"title": "The Song of Achilles", "author": "Madeline Miller", "year": 2011, "status": "Borrowed"},
             {"title": "Middlesex", "author": "Jeffrey Eugenides", "year": 2002, "status": "Borrowed"},

             ]

    @staticmethod
    def print_books():
        print("\nBOOKS LIST")
        print(f"--" * 30)
        for i, book in enumerate(Information.books, start=1):
            print(f"{i} . {book['title']} - {book['author']} - {book['year']} - {book['status']}")
        print(f"--" * 30)

    @staticmethod
    def printed_menu():
        print(f"\nThe main menu")
        print("────୨ৎ────────୨ৎ────")
        print("1. Adding Book")
        print("2. List of Book")
        print("3. Searching Book")
        print("4. Borrowing Book")
        print("5. Returning Book")
        print("6. Exit")
        while True:
             choice = input("Enter your choice: ")
             if choice == "1":
                BookManager.add_books()
             elif choice == "2":
                Information.print_books()
             elif choice == "3":
                BookManager.search_books()
             elif choice == "4":
                 BookManager.borrowing_book()
             elif choice == "5":
                 BookManager.return_book()
             elif choice == "6":
                 pass




class BookManager:

    @staticmethod
    def add_books():
        if not Information.books:
            print(f"Library list is empty")
            return
        book_title = input("Enter the name of the book you want to add, press q to exit: ")
        if book_title == "q":
            print(f"exiting")
            Information.printed_menu()
        elif not book_title:
            print(f"book title is empty")
        else:
             try:
                int(book_title)
                print(f"Book title must be a name not a number")

             except ValueError:
                print(f"{book_title} added successfully")
                new_book = {
                    "title": book_title,
                    "author": "Unknown",
                    "year": "Unknown",
                    "status": "available"
                }
                Information.books.append(new_book)

    @staticmethod
    def search_books():
        if not Information.books:
            print(f"No books available at the moment")
            return
        search_book = input("Enter the book you are looking for : ").strip().lower()
        found = False
        for book in Information.books:
            if search_book in book["title"].lower():
                print(f"Book {book['title']} found successfully")
                found = True
        if not found:
            print(f"Book {search_book} not found")
    @staticmethod
    def borrowing_book():
        if not Information.books:
            print(f"Book list is empty at the moment")
            return
        borrowed_book = input("Enter the book you are going to borrow : ").strip().lower()
        found = False

        for book in Information.books:
            if borrowed_book in book["title"].lower():
                found = True
                if book["status"] == "Borrowed":
                    print(f"Book {book['title']} is already borrowed")
                    continue

                borrowing = input(f"{book["title"]} is available, Are you sure about borrowing it? (y/n): ").strip().lower()
                if borrowing == "y":
                    book["status"] = "borrowed"
                    print(f"Book {book['title']} borrowing successfully")
                else:
                    print(f"Book {book['title']} borrowing failed")
        if not found:
            print(f"Book '{borrowed_book}' not found ")
    @staticmethod
    def return_book():
        returning = input(f"Enter the book you are going to return : ").strip().lower()
        found = False
        for book in Information.books:
            if returning in book["title"].lower():
                found = True
                print(f"Book {returning} returned successfully")
                book["status"] = "Available"
        if not found:
            print(f"The book you want to return is not for this library, Talk to the librarian.")







Information.printed_menu()




















