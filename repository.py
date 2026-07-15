from __future__ import annotations

import json

from core.models.case import Case
from storage.sqlite import SQLiteManager


class CaseRepository:

    def __init__(self, database: str = "data/cases.db"):

        self.db = SQLiteManager(database)

    # -----------------------------
    # Case
    # -----------------------------

    def save_case(self, case: Case):

        metadata = json.dumps(
            case.metadata,
            ensure_ascii=False
        )

        self.db.execute(
            """
            INSERT OR REPLACE INTO cases
            (
                id,
                case_number,
                title,
                description,
                status,
                created_at,
                updated_at,
                metadata
            )
            VALUES
            (
                ?,?,?,?,?,?,?,?
            )
            """,
            (
                case.id,
                case.case_number,
                case.title,
                case.description,
                case.status,
                case.created_at.isoformat(),
                case.updated_at.isoformat(),
                metadata,
            ),
        )

        return case.id

    def load_case(self, case_id: str):

        row = self.db.fetchone(

            "SELECT * FROM cases WHERE id=?",

            (case_id,)

        )

        if row is None:

            return None

        return Case(

            id=row["id"],

            case_number=row["case_number"],

            title=row["title"],

            description=row["description"],

            status=row["status"],

            metadata=json.loads(
                row["metadata"] or "{}"
            )

        )

    def delete_case(self, case_id: str):

        self.db.execute(

            "DELETE FROM cases WHERE id=?",

            (case_id,)

        )

    def list_cases(self):

        rows = self.db.fetchall(

            """
            SELECT *
            FROM cases
            ORDER BY created_at DESC
            """

        )

        return [

            Case(

                id=row["id"],

                case_number=row["case_number"],

                title=row["title"],

                description=row["description"],

                status=row["status"],

                metadata=json.loads(
                    row["metadata"] or "{}"
                )

            )

            for row in rows

        ]

    def update_case(self, case: Case):

        self.save_case(case)