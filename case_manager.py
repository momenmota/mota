from core.models.case import Case


class CaseManager:

    def __init__(self):

        self.case: Case | None = None

    def load(self, case: Case):

        self.case = case

    def get(self):

        return self.case