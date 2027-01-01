"""Check a fictional ICS with a timezone defined inside the file."""
from datetime import timedelta, timezone
from pathlib import Path
import unittest
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

try:
    from ical.calendar_stream import IcsCalendarStream
    from ical.exceptions import CalendarParseError
except ImportError:
    IcsCalendarStream = None
    CalendarParseError = None

SOURCE = Path(__file__).parent / 'samples/structure/custom-vtimezone.ics'
MISSING = SOURCE.with_name('missing-vtimezone.ics')


class CustomTimezoneTests(unittest.TestCase):
    def test_self_contained_zone_and_crlf(self):
        data = SOURCE.read_bytes()
        self.assertNotIn(b'\n', data.replace(b'\r\n', b''))
        self.assertIn(b'TZID:Custom/Workshop\r\n', data)
        self.assertIn(b'TZOFFSETTO:+0545\r\n', data)
        self.assertIn(b'DTSTART;TZID=Custom/Workshop:20300110T090000\r\n', data)
        with self.assertRaises(ZoneInfoNotFoundError):
            ZoneInfo('Custom/Workshop')

    def test_missing_zone_retains_event_but_omits_definition(self):
        data = SOURCE.read_bytes()
        first = data.index(b'BEGIN:VTIMEZONE\r\n')
        last = data.index(b'END:VTIMEZONE\r\n') + len(b'END:VTIMEZONE\r\n')
        self.assertEqual(MISSING.read_bytes(), data[:first] + data[last:])
        self.assertIn(b'DTSTART;TZID=Custom/Workshop:20300110T090000\r\n', MISSING.read_bytes())

    @unittest.skipUnless(IcsCalendarStream, 'Optional ical library checks the missing zone.')
    def test_missing_zone_is_not_silently_assumed(self):
        with self.assertRaises(CalendarParseError):
            IcsCalendarStream.calendar_from_ics(MISSING.read_text())

    @unittest.skipUnless(IcsCalendarStream, 'Optional ical library checks the embedded zone.')
    def test_embedded_zone_defines_the_event_instant(self):
        calendar = IcsCalendarStream.calendar_from_ics(SOURCE.read_text())
        self.assertEqual(len(calendar.events), 1)
        event = calendar.events[0]
        self.assertEqual(event.dtstart.utcoffset(), timedelta(hours=5, minutes=45))
        self.assertEqual(event.dtstart.astimezone(timezone.utc).isoformat(), '2030-01-10T03:15:00+00:00')
        self.assertEqual(event.dtend - event.dtstart, timedelta(hours=1))


if __name__ == '__main__':
    unittest.main()
