from pathlib import Path

from storage.sqlite import SQLiteManager


class MigrationManager:

    def __init__(self, database: str = "data/cases.db"):
        self.db = SQLiteManager(database)

    def migrate(self):

        schema = Path(__file__).with_name("schema.sql").read_text(
            encoding="utf-8"
        )

        self.db.script(schema)

        return True