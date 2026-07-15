import re


class TimelineBuilder:

    TIME_PATTERN = re.compile(

        r"\d{1,2}:\d{2}"

    )

    def build(self, facts):

        result = []

        for fact in facts:

            if not fact.source_text:

                continue

            m = self.TIME_PATTERN.search(

                fact.source_text

            )

            if not m:

                continue

            result.append(

                {

                    "time": m.group(),

                    "fact": fact

                }

            )

        result.sort(

            key=lambda x: x["time"]

        )

        return result