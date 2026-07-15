from storage.migrations import MigrationManager
from storage.repository import CaseRepository

from core.models.case import Case


def test_repository():

    MigrationManager("data/test_cases.db").migrate()

    repo = CaseRepository("data/test_cases.db")

    case = Case(

        case_number="2026/1",

        title="قضية تجريبية"

    )

    repo.save_case(case)

    loaded = repo.load_case(case.id)

    assert loaded is not None

    assert loaded.title == "قضية تجريبية"

    cases = repo.list_cases()

    assert len(cases) >= 1

    repo.delete_case(case.id)

    assert repo.load_case(case.id) is None