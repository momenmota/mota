from __future__ import annotations

import sqlite3
from pathlib import Path


class SQLiteManager:
    """
    مدير قاعدة بيانات SQLite.
    """

    def __init__(self, database: str = "data/cases.db"):

        self.database = Path(database)

        self.database.parent.mkdir(parents=True, exist_ok=True)

    def connect(self) -> sqlite3.Connection:

        connection = sqlite3.connect(self.database)

        connection.row_factory = sqlite3.Row

        return connection

    def execute(self, query: str, parameters: tuple = ()):

        with self.connect() as connection:

            cursor = connection.cursor()

            cursor.execute(query, parameters)

            connection.commit()

            return cursor

    def executemany(self, query: str, values: list[tuple]):

        with self.connect() as connection:

            cursor = connection.cursor()

            cursor.executemany(query, values)

            connection.commit()

            return cursor

    def fetchone(self, query: str, parameters: tuple = ()):

        with self.connect() as connection:

            cursor = connection.cursor()

            cursor.execute(query, parameters)

            return cursor.fetchone()

    def fetchall(self, query: str, parameters: tuple = ()):

        with self.connect() as connection:

            cursor = connection.cursor()

            cursor.execute(query, parameters)

            return cursor.fetchall()

    def script(self, sql: str):

        with self.connect() as connection:

            connection.executescript(sql)

            connection.commit()

    def close(self):

        pass