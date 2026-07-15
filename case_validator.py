from core.models.case import Case


class CaseValidator:

    @staticmethod
    def validate(case: Case):

        if not case.case_number:

            raise ValueError("Case number required")

        if not case.title:

            raise ValueError("Case title required")

        return True