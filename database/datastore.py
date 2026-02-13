import sqlite3

class Database:
    def __init__(self, filename):
        """
        :param filename: File name for the database
        :type filename: str
        """
        self.conn = sqlite3.connect(filename)
        self.cursor = self.conn.cursor()

    def create_tables(self, name, columns):
        """
        :param name: Table name
        :type name: str
        :param columns: List of column names with types
        :type columns: list of str
        """
        query = f"CREATE TABLE IF NOT EXISTS {name} ({', '.join(columns)})"
        self.cursor.execute(query)
        self.conn.commit()

    def insert(self, table, cols, vals):
        """
        :param table: Table name
        :type table: str
        :param cols: List of column names
        :type cols: list of str
        :param vals: list of values
        :type vals: list of any
        """
        query = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join(['?' for _ in vals])})"
        self.cursor.execute(query, vals)
        self.conn.commit()
        return self.cursor.lastrowid


    def update(self, table, where, set_val):
        """
        :param table: Table name
        :type table: str
        :param where: filter by column name
        :type where: list of str
        :param set_val: column to be changed
        :type set_val: list of any
        """
        query = f"UPDATE {table} SET {set_val[0]} = ? WHERE {where[0]} = ?"
        self.cursor.execute(query, (set_val[1], where[1]))
        self.conn.commit()

    def get_by(self, table, cols, vals, order=None, condition="AND"):
        """
        :param condition: 'AND' or 'OR'
        :param order: Order column name
        :param table: Table name
        :type table: str
        :param cols: column names
        :type cols: list of str
        :param vals: values
        :type vals: list of any
        """
        conditions = [f"{col} = ?" for col in cols]
        query = f"SELECT * FROM {table} WHERE {f' {condition} '.join(conditions)}"
        if order:
            query += f" ORDER BY {order}"
        return self.cursor.execute(query, vals)

    def delete(self, table, col, val):
        """
        :param table: Table name
        :type table: str
        :param col: column names
        :type col: str
        :param val: values
        :type val: any
        """
        self.cursor.execute(f"DELETE FROM {table} WHERE {col} = ?", (val,))
        self.conn.commit()

    def get_by_column(self, table, col, val):
        """
        :param table: Table name
        :type table: str
        :param col: column names
        :type col: str
        :param val: values
        :type val: any
        """
        return self.cursor.execute(f"SELECT * FROM {table} WHERE {col} = ?", (val,))

    def get_all(self, table):
        """
        :param table: Table name
        :type table: str
        :return: All rows
        :rtype: cursor
        """
        return self.cursor.execute(f"SELECT * FROM {table}")