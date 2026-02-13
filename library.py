from models.book import Book
from models.book_inventory import BookInventory

class Library:
    def __init__(self, data):
        """
        :param data: Database instance
        :type data: Database
        """
        self.data = data
        self.init_tables()

    def create_book(self, author, title, year, copies=1):
        """
        :param copies: number of inventory instancies to create for the existing book
        :param year: release year of the book
        :param title: title of the book
        :type title: string
        :param author: Book author
        :type author: string
        """
        book = Book(title=title, author=author)
        cols, vals = book.insert_query()
        book.id = self.data.insert(Book.TABLE, cols, vals)
        for copy in range(copies):
            self.add_inventory(book, year=year)
        return f"New Book \"{book.author} - {book.title}\" {copies} {"copy" if copies==1 else "copies"} added."

    def add_inventory(self, book, year, state=0, copies=1):
        """
        :param copies: number of inventory instancies to create for the new book
        :param book: parent book instance
        :type book: Book
        :param year: Year of the book
        :type year: int
        :param state: State of the book 0 - free 1 - taken
        :type state: int
        """
        inventory = BookInventory(book, year, state)
        cols, vals = inventory.insert_query()
        for copy in range(copies):
            self.data.insert(BookInventory.TABLE, cols, vals)
        return f"Book \"{book.author} - {book.title}\" {copies} {"copy" if copies==1 else "copies"} added to inventory."

    def search_books(self, phrase):
        """
        FIXME can be done with one database call with table join
        Find in a book from inventory
        :param phrase: search phrase
        :type phrase: str
        :return: list of inventory books
        :rtype list of BookInventory
        """
        cursor_book = self.data.get_by(Book.TABLE, [Book.AUTHOR, Book.TITLE], [phrase, phrase], condition="OR")
        rows = cursor_book.fetchall()
        book_inventories = []
        for row in rows:
            book = Book(ids=row[0], title=row[1], author=row[2])
            print(book.author)
            cursor_inventory = self.data.get_by(
                BookInventory.TABLE,
                [f"{Book.TABLE}_id"],
                [book.id],
                order=f"{BookInventory.YEAR} DESC",
                condition="OR")
            inventory_rows = cursor_inventory.fetchall()
            for inventory_row in inventory_rows:
                book_inventories.append(
                    BookInventory(
                        book,
                        id_inventory=inventory_row[0],
                        year=inventory_row[1],
                        state=inventory_row[2])
                )
        return book_inventories


    def init_tables(self):
        """
        Initialize tables
        """
        self.data.create_tables(Book.TABLE, Book.columns())
        self.data.create_tables(BookInventory.TABLE, BookInventory.columns())

    def get_book_by_id(self, ids):
        """
        :param ids: Book id
        :type ids: int
        :return: Book instance
        :rtype: Book
        """
        cursor = self.data.get_by_column(Book.TABLE, "id", ids)
        row = cursor.fetchone()
        return Book(ids=row[0], title=row[1], author=row[2])

    def get_all_books(self):
        """
        :return: All books
        :rtype: list of Book
        """
        cursor = self.data.get_all(Book.TABLE)
        rows = cursor.fetchall()
        books = []
        for row in rows:
            books.append(Book(ids=row[0], title=row[1], author=row[2]))
        return books

    def get_book_inventories(self, book, state):
        """
        :return: All book inventories
        :rtype: list of BookInventory
        """
        cursor = self.data.get_by(BookInventory.TABLE, [f"{Book.TABLE}_id", BookInventory.STATE], [book.id, state])
        rows = cursor.fetchall()
        inventories = []
        for row in rows:
            book = self.get_book_by_id(row[3])
            inventories.append(BookInventory(book, id_inventory=row[0], year=row[1], state=row[2]))
        return inventories

    def delete_book(self, book):
        """
        :param book: Book instance
        :type book: Book
        """
        self.data.delete(Book.TABLE, "id", book.id)
        self.data.delete(BookInventory.TABLE, f"{Book.TABLE}_id", book.id)

    def rent_a_book(self, book):
        """
        :param book: Book instance
        :type book: Book
        :return: str
        """
        inventories = self.get_book_inventories(book, 0)
        if len(inventories) == 0:
            return "No free books available"
        self.data.update(BookInventory.TABLE, ["id", inventories[0].id_inventory], [BookInventory.STATE, 1])
        return f"Book \"{book.author} - {book.title}\" rented. {len(inventories)-1} books available"

    def return_book(self, book):
        """
        :param book: Book instance
        :type book: Book
        :return: str
        """
        inventories = self.get_book_inventories(book, 1)
        if len(inventories) == 0:
            return "Not our book. All books in stock"
        self.data.update(BookInventory.TABLE, ["id", inventories[0].id_inventory], [BookInventory.STATE, 0])
        return f"Book \"{book.author} - {book.title}\" returned"