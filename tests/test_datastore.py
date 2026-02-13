import tempfile
import unittest
import os
from database.datastore import Database


class TestDatabase(unittest.TestCase):
    def setUp(self):
        self.db_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.db = Database(self.db_file.name)

    def tearDown(self):
        self.db.conn.close()

    def test_create_insert_and_delete(self):
        self.db.create_tables("test_table", ["id INTEGER PRIMARY KEY", "test_column TEXT"])
        test_id = self.db.insert("test_table", ["test_column"], ["test_data"])

        result = self.db.get_by_column("test_table", "id", test_id)
        row = result.fetchone()
        self.assertEqual(row[1], "test_data")

        self.db.delete("test_table", "id", test_id)
        result = self.db.get_by_column("test_table", "id", test_id)
        row = result.fetchone()
        self.assertEqual(row, None)

    def test_create_insert_multiple_and_get_all(self):
        self.db.create_tables("test_table", ["id INTEGER PRIMARY KEY", "test_column TEXT"])

        self.db.insert("test_table", ["test_column"], ["test_data 0"])
        self.db.insert("test_table", ["test_column"], ["test_data 1"])

        result = self.db.get_all("test_table")
        rows = result.fetchall()
        self.assertEqual(len(rows), 2)
        for i in range(len(rows)):
            self.assertEqual(rows[i][1], f"test_data {i}")

    def test_create_insert_and_update(self):
        self.db.create_tables("test_table", ["id INTEGER PRIMARY KEY", "test_column TEXT"])

        test_id = self.db.insert("test_table", ["test_column"], ["test_value"])

        self.db.update("test_table", ["id", test_id], ["test_column", "updated_value"])

        result = self.db.get_by_column("test_table", "id", test_id)
        row = result.fetchone()
        self.assertEqual(row[1], "updated_value")

    def test_create_insert_and_get_by(self):
        self.db.create_tables("test_table", ["id INTEGER PRIMARY KEY", "test_column TEXT"])

        test_id = self.db.insert("test_table", ["test_column"], ["test_value"])

        result = self.db.get_by("test_table", ["id", "test_column"], [test_id, "test_value"])
        row = result.fetchone()
        self.assertEqual(row[1], "test_value")

if __name__ == "__main__":
    unittest.main()