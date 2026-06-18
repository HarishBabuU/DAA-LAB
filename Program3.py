def library_book_search(id):
    library = {
        1: "The Great Gatsby",
        2: "To Kill a Mockingbird",
        3: "1984",
        4: "Pride and Prejudice",
        5: "The Catcher in the Rye"
    }
    
    if id in library:
        print(f"Book found: {library[id]}")
    else:
        print("Book not found in the library")

library_book_search(3)