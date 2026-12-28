"""Check the intended recurrence and exception in the fictional calendar."""
from datetime import datetime
from pathlib import Path
import unittest
from zoneinfo import ZoneInfo


class CalendarFixtureTest(unittest.TestCase):
    def test_timezone_exclusion_and_moved_instance(self):
        path = Path(__file__).parent / 'samples/structure/zoned-recurring-moved.ics'
        data = path.read_bytes()
        self.assertNotIn(b'\n', data.replace(b'\r\n', b''))
        lines = data.decode('utf-8').split('\r\n')
        self.assertTrue(all(len(line.encode('utf-8')) <= 75 for line in lines))
        events = []
        for line in lines:
            if line == 'BEGIN:VEVENT':
                events.append({})
            elif events and ':' in line and not line.startswith(' '):
                key, value = line.split(':', 1)
                if key != 'END':
                    events[-1][key] = value
        first, moved = events
        self.assertEqual(first['UID'], moved['UID'])
        self.assertEqual(first['RRULE'], 'FREQ=WEEKLY;COUNT=4')
        self.assertEqual(first['EXDATE;TZID=Europe/Berlin'], '20300408T090000')
        self.assertEqual(moved['RECURRENCE-ID;TZID=Europe/Berlin'], '20300401T090000')
        self.assertEqual(moved['DTSTART;TZID=Europe/Berlin'], '20300402T121500')
        zone = ZoneInfo('Europe/Berlin')
        def instant(value):
            return datetime.strptime(value, '%Y%m%dT%H%M%S').replace(tzinfo=zone)
        self.assertEqual(instant(first['DTSTART;TZID=Europe/Berlin']).utcoffset().total_seconds(), 3600)
        self.assertEqual(instant(moved['RECURRENCE-ID;TZID=Europe/Berlin']).utcoffset().total_seconds(), 7200)


if __name__ == '__main__':
    unittest.main()
