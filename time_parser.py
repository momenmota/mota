import re


class TimeParser:

    """
    استخراج الوقت من النص.
    """

    TIME_PATTERNS = [

        re.compile(r"\b([01]?\d|2[0-3]):([0-5]\d)\b"),

        re.compile(r"الساعة\s+([01]?\d|2[0-3])[:.]([0-5]\d)"),

        re.compile(r"الساعة\s+([01]?\d|2[0-3])"),

    ]

    def extract(self, text: str):

        for pattern in self.TIME_PATTERNS:

            match = pattern.search(text)

            if match:

                if len(match.groups()) == 2:

                    hour = int(match.group(1))

                    minute = int(match.group(2))

                else:

                    hour = int(match.group(1))

                    minute = 0

                return {

                    "hour": hour,

                    "minute": minute,

                    "text": match.group(0)

                }

        return None