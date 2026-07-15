from modules.case.case_factory import CaseFactory
from modules.case.case_manager import CaseManager
from modules.case.case_validator import CaseValidator


def test_case():

    case = CaseFactory.create(
        "2026/741",
        "قضية ميناء الشرق"
    )

    CaseValidator.validate(case)

    manager = CaseManager()

    manager.load(case)

    assert manager.get().title == "قضية ميناء الشرق"