from models.book import Book


class BookInventory(Book):
    TABLE = "book_inventory"
    YEAR = "year"
    STATE = "state"
    def __init__(self, book, year, state, id_inventory=0):
        """
        :param book: Book relational object
        :type book: Book
        :param year: Year of the book
        :type year: int
        :param state: State of the book
        :type state: int
        """
        super().__init__(ids=book.id, title=book.title, author=book.author)
        self.year = year
        self.state = state
        self.id_inventory = id_inventory

    @staticmethod
    def columns():
        """
        :return: List of column names with data types
        :rtype: list
        """
        return ["id INTEGER PRIMARY KEY",
                f"{BookInventory.YEAR} INTEGER",
                f"{BookInventory.STATE} INTEGER",
                f"{Book.TABLE}_id INTEGER",
                f"FOREIGN KEY({Book.TABLE}_id) REFERENCES {Book.TABLE}(id) ON DELETE CASCADE",
                ]

    def insert_query(self):
        """
        :return: List of column names with data
        :rtype: list, list
        """
        return  [f"{Book.TABLE}_id", BookInventory.YEAR, BookInventory.STATE], [self.id, self.year, self.state]