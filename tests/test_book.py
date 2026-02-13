import unittest
from models.book import Book


class TestBook(unittest.TestCase):
    AUTHOR = "test author"
    TITLE = "test title"
    def test_init_with_defaults(self):
        book = Book(TestBook.TITLE, TestBook.AUTHOR)
        self.assertEqual(book.id, 0)
        self.assertEqual(book.title, TestBook.TITLE)
        self.assertEqual(book.author, TestBook.AUTHOR)

    def test_init_with_custom_id(self):
        book = Book(TestBook.TITLE, TestBook.AUTHOR, ids=42)
        self.assertEqual(book.id, 42)
        self.assertEqual(book.title, TestBook.TITLE)
        self.assertEqual(book.author, TestBook.AUTHOR)

    def test_title_and_author_types(self):
        book = Book("", "")  # Empty strings
        self.assertEqual(book.title, "")
        self.assertEqual(book.author, "")

        book = Book(TestBook.TITLE * 100, TestBook.AUTHOR)  # Long title
        self.assertEqual(len(book.title), len(TestBook.TITLE * 100))
        self.assertEqual(book.author, TestBook.AUTHOR)


if __name__ == '__main__':
    unittest.main()