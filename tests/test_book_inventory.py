import unittest
from models.book import Book
from models.book_inventory import BookInventory


class TestBookInventory(unittest.TestCase):
    AUTHOR = "test author"
    TITLE = "test title"
    YEAR = 2026

    def test_init_with_defaults(self):
        book = Book(TestBookInventory.TITLE, TestBookInventory.AUTHOR)
        inventory = BookInventory(book, TestBookInventory.YEAR, 0)
        self.assertEqual(inventory.id_inventory, 0)
        self.assertEqual(inventory.title, TestBookInventory.TITLE)
        self.assertEqual(inventory.author, TestBookInventory.AUTHOR)
        self.assertEqual(inventory.year, TestBookInventory.YEAR)
        self.assertEqual(inventory.state, 0)

    def test_init_with_custom_id(self):
        book = Book(TestBookInventory.TITLE, TestBookInventory.AUTHOR, ids=42)
        inventory = BookInventory(book, TestBookInventory.YEAR, 1, 67)
        self.assertEqual(inventory.id, 42)
        self.assertEqual(inventory.id_inventory, 67)
        self.assertEqual(inventory.title, TestBookInventory.TITLE)
        self.assertEqual(inventory.author, TestBookInventory.AUTHOR)
        self.assertEqual(inventory.year, TestBookInventory.YEAR)
        self.assertEqual(inventory.state, 1)

    def test_title_and_author_types(self):
        book = Book("", "")  # Empty strings
        inventory = BookInventory(book, TestBookInventory.YEAR, 0)
        self.assertEqual(inventory.id_inventory, 0)
        self.assertEqual(inventory.title, "")
        self.assertEqual(inventory.author, "")
        self.assertEqual(inventory.year, TestBookInventory.YEAR)
        self.assertEqual(inventory.state, 0)


if __name__ == '__main__':
    unittest.main()