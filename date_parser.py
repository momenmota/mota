import re
from datetime import date, datetime


class DateParser:
    """
    استخراج التاريخ من النص.
    """

    MONTHS = {
        "يناير": 1,
        "فبراير": 2,
        "مارس": 3,
        "أبريل": 4,
        "ابريل": 4,
        "مايو": 5,
        "يونيو": 6,
        "يوليو": 7,
        "أغسطس": 8,
        "اغسطس": 8,
        "سبتمبر": 9,
        "أكتوبر": 10,
        "اكتوبر": 10,
        "نوفمبر": 11,
        "ديسمبر": 12,
    }

    def extract(self, text: str):

        m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", text)
        if m:
            return date(
                int(m.group(1)),
                int(m.group(2)),
                int(m.group(3)),
            )

        m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
        if m:
            return date(
                int(m.group(3)),
                int(m.group(2)),
                int(m.group(1)),
            )

        m = re.search(r"(\d{1,2})-(\d{1,2})-(\d{4})", text)
        if m:
            return date(
                int(m.group(3)),
                int(m.group(2)),
                int(m.group(1)),
            )

        m = re.search(
            r"(\d{1,2})\s+(يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر)\s+(\d{4})",
            text,
        )

        if m:

            day = int(m.group(1))

            month = self.MONTHS[m.group(2)]

            year = int(m.group(3))

            return date(year, month, day)

        if "اليوم" in text:

            return date.today()

        if "أمس" in text:

            return date.fromordinal(
                date.today().toordinal() - 1
            )

        if "غداً" in text or "غدا" in text:

            return date.fromordinal(
                date.today().toordinal() + 1
            )

        return None