import re

from core.models.event_list import EventList
from core.models.legal_event import LegalEvent


class EventExtractor:

    VERBS = [

        "دخل",
        "خرج",
        "قتل",
        "شاهد",
        "سرق",
        "أخفى",
        "أحرق",
        "غادر",
        "اتصل",
        "قابل",
        "هدد",
        "نقل",
        "أطلق",
        "استلم",
        "سلم"

    ]

    def extract(self, sentence: str):

        result = EventList()

        words = sentence.split()

        for i, word in enumerate(words):

            if word not in self.VERBS:
                continue

            subject = ""

            obj = ""

            if i > 0:
                subject = words[i - 1]

            if i < len(words) - 1:
                obj = words[i + 1]

            result.add(

                LegalEvent(

                    verb=word,

                    subject=subject,

                    object=obj,

                    sentence=sentence

                )

            )

        return result