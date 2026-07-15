from engines.timeline.event_sorter import EventSorter
from engines.timeline.sequence_builder import SequenceBuilder


class TimelineEngine:

    def __init__(self):

        self.sorter = EventSorter()

        self.builder = SequenceBuilder()

    def build(self, events):

        # ترتيب زمني

        ordered = self.sorter.sort(events)

        # حاليا لا توجد علاقات زمنية مستخرجة

        relations = []

        try:

            ordered = self.builder.build(

                ordered,

                relations

            )

        except Exception:

            pass

        return ordered