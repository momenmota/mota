import re
from datetime import timedelta


class RelativeTimeParser:
    """
    يحول الزمن النسبي إلى Timedelta.
    """

    PATTERNS = [

        (r"قبل\s+(\d+)\s+دقيقة", "minutes", -1),
        (r"بعد\s+(\d+)\s+دقيقة", "minutes", 1),

        (r"قبل\s+(\d+)\s+دقائق", "minutes", -1),
        (r"بعد\s+(\d+)\s+دقائق", "minutes", 1),

        (r"قبل\s+(\d+)\s+ساعة", "hours", -1),
        (r"بعد\s+(\d+)\s+ساعة", "hours", 1),

        (r"قبل\s+(\d+)\s+ساعات", "hours", -1),
        (r"بعد\s+(\d+)\s+ساعات", "hours", 1),

        (r"قبل\s+(\d+)\s+يوم", "days", -1),
        (r"بعد\s+(\d+)\s+يوم", "days", 1),

        (r"قبل\s+(\d+)\s+أيام", "days", -1),
        (r"بعد\s+(\d+)\s+أيام", "days", 1),

        (r"قبل\s+(\d+)\s+أسبوع", "weeks", -1),
        (r"بعد\s+(\d+)\s+أسبوع", "weeks", 1),

        (r"قبل\s+(\d+)\s+أسابيع", "weeks", -1),
        (r"بعد\s+(\d+)\s+أسابيع", "weeks", 1),
    ]

    def extract(self, text: str):

        for pattern, unit, sign in self.PATTERNS:

            m = re.search(pattern, text)

            if not m:
                continue

            value = int(m.group(1)) * sign

            if unit == "minutes":
                return timedelta(minutes=value)

            if unit == "hours":
                return timedelta(hours=value)

            if unit == "days":
                return timedelta(days=value)

            if unit == "weeks":
                return timedelta(weeks=value)

        if "فورًا" in text or "فورا" in text:
            return timedelta(seconds=0)

        if "بعدها مباشرة" in text:
            return timedelta(seconds=1)

        if "لاحقًا" in text:
            return timedelta(hours=1)

        return None