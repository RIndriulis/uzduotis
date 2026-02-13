import os
import tempfile
import unittest

from database.datastore import Database
from library import Library
from models.book import Book
from models.book_inventory import BookInventory

class TestLibrary(unittest.TestCase):
    AUTHOR = "test author"
    TITLE = "test title"
    YEAR = 2026

    def setUp(self):
        self.temp_db_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db_file.close()

        self.database = Database(self.temp_db_file.name)
        self.library = Library(data=self.database)

    def tearDown(self):
        self.database.conn.close()
        os.unlink(self.temp_db_file.name)

    def test_create_two_books(self):
        result = self.library.create_book(
            author=TestLibrary.AUTHOR,
            title=TestLibrary.TITLE,
            year=TestLibrary.YEAR,
            copies=2
        )

        self.assertEqual(f"New Book \"{TestLibrary.AUTHOR} - {TestLibrary.TITLE}\" 2 copies added.", result)

    def test_create_book(self):
        result = self.library.create_book(
            author=TestLibrary.AUTHOR,
            title=TestLibrary.TITLE,
            year=TestLibrary.YEAR
        )

        self.assertEqual(f"New Book \"{TestLibrary.AUTHOR} - {TestLibrary.TITLE}\" 1 copy added.", result)

    def test_book_values(self):
        self.library.create_book(
            author=TestLibrary.AUTHOR,
            title=TestLibrary.TITLE,
            year=TestLibrary.YEAR
        )

        books = self.library.get_all_books()

        self.assertEqual(len(books), 1)
        self.assertEqual(books[0].author, TestLibrary.AUTHOR)
        self.assertEqual(books[0].title, TestLibrary.TITLE)

    def test_inventory_create_rent_and_return(self):
        self.library.create_book(
            author=TestLibrary.AUTHOR,
            title=TestLibrary.TITLE,
            year=TestLibrary.YEAR
        )

        books = self.library.get_all_books()

        inventory = self.library.get_book_inventories(books[0], 0)
        self.assertEqual(len(inventory), 1)
        self.assertEqual(inventory[0].author, TestLibrary.AUTHOR)
        self.assertEqual(inventory[0].title, TestLibrary.TITLE)
        self.assertEqual(inventory[0].year, TestLibrary.YEAR)

        result = self.library.rent_a_book(books[0])
        self.assertEqual(f"Book \"{TestLibrary.AUTHOR} - {TestLibrary.TITLE}\" rented. 0 books available", result)
        inventory = self.library.get_book_inventories(books[0], 0)
        self.assertEqual(len(inventory), 0)

        result = self.library.rent_a_book(books[0])
        self.assertEqual("No free books available", result)

        result = self.library.return_book(books[0])
        self.assertEqual(f"Book \"{TestLibrary.AUTHOR} - {TestLibrary.TITLE}\" returned", result)
        inventory = self.library.get_book_inventories(books[0], 0)
        self.assertEqual(len(inventory), 1)

        result = self.library.return_book(books[0])
        self.assertEqual("Not our book. All books in stock", result)

    def test_book_search(self):
        self.library.create_book(
            author=TestLibrary.AUTHOR,
            title=TestLibrary.TITLE,
            year=TestLibrary.YEAR
        )

        result = self.library.search_books(TestLibrary.TITLE)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].author, TestLibrary.AUTHOR)

        result = self.library.search_books(TestLibrary.AUTHOR)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].author, TestLibrary.AUTHOR)

if __name__ == '__main__':
    unittest.main()