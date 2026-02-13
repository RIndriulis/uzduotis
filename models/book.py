class Book:
    TABLE = "books"
    TITLE = "title"
    AUTHOR = "author"
    def __init__(self, title, author, ids=0):
        """
        :param title: Book title
        :type title: string
        :param author: Book author
        :type author: string
        """
        self.id = ids
        self.title = title
        self.author = author

    @staticmethod
    def columns():
        """
        :return: List of column names with data types
        :rtype: list
        """
        return ["id INTEGER PRIMARY KEY", f"{Book.TITLE} TEXT", f"{Book.AUTHOR} TEXT"]

    def insert_query(self):
        """
        :return: List of column names with data
        :rtype: list, list
        """
        return  [Book.TITLE, Book.AUTHOR], [self.title, self.author]