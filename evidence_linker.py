class EvidenceLinker:

    def link(

        self,

        facts,

        evidences

    ):

        result = []

        for evidence in evidences:

            for fact in facts:

                if evidence.related_to == fact.subject:

                    result.append(

                        (

                            evidence,

                            fact

                        )

                    )

        return result