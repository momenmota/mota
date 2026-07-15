from core.models.case import Case


class CaseFactory:

    @staticmethod
    def create(case_number: str, title: str):

        return Case(

            case_number=case_number,

            title=title

        )