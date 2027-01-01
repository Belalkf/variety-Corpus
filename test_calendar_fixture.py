"""Check the intended recurrence and exception in the fictional calendar."""
from datetime import datetime
from pathlib import Path
import unittest
from zoneinfo import ZoneInfo

try:
    from dateutil.rrule import rruleset, rrulestr
except ImportError:
    rruleset = rrulestr = None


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
        unfolded = data.replace(b'\r\n ', b'').decode('utf-8')
        self.assertIn('DESCRIPTION:Weekly review across the daylight saving change\\, with an exception moved to a different day.', unfolded)
        zone = ZoneInfo('Europe/Berlin')
        def instant(value):
            return datetime.strptime(value, '%Y%m%dT%H%M%S').replace(tzinfo=zone)
        self.assertEqual(instant(first['DTSTART;TZID=Europe/Berlin']).utcoffset().total_seconds(), 3600)
        self.assertEqual(instant(moved['RECURRENCE-ID;TZID=Europe/Berlin']).utcoffset().total_seconds(), 7200)

    @unittest.skipUnless(rrulestr, 'Optional python-dateutil checks recurrence expansion.')
    def test_reference_recurrence_and_moved_instance(self):
        path = Path(__file__).parent / 'samples/structure/zoned-recurring-moved.ics'
        events = []
        for line in path.read_text().splitlines():
            if line == 'BEGIN:VEVENT':
                events.append({})
            elif events and ':' in line and not line.startswith(' '):
                key, value = line.split(':', 1)
                events[-1][key] = value
        first, moved = events
        zone = ZoneInfo('Europe/Berlin')
        def instant(value):
            return datetime.strptime(value, '%Y%m%dT%H%M%S').replace(tzinfo=zone)
        recurrence = rruleset()
        recurrence.rrule(rrulestr(first['RRULE'], dtstart=instant(first['DTSTART;TZID=Europe/Berlin'])))
        recurrence.exdate(instant(first['EXDATE;TZID=Europe/Berlin']))
        recurrence.exdate(instant(moved['RECURRENCE-ID;TZID=Europe/Berlin']))
        recurrence.rdate(instant(moved['DTSTART;TZID=Europe/Berlin']))
        self.assertEqual([date.astimezone(ZoneInfo('UTC')).isoformat() for date in recurrence],
                         ['2030-03-25T08:00:00+00:00', '2030-04-02T10:15:00+00:00',
                          '2030-04-15T07:00:00+00:00'])


if __name__ == '__main__':
    unittest.main()
