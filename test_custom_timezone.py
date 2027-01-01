"""Check a fictional ICS with a timezone defined inside the file."""
from datetime import datetime, timedelta, timezone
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
SEASONAL = SOURCE.with_name('seasonal-vtimezone.ics')
GAP = SOURCE.with_name('seasonal-gap.ics')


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

    def test_seasonal_zone_has_transition_rules_and_crlf(self):
        data = SEASONAL.read_bytes()
        self.assertNotIn(b'\n', data.replace(b'\r\n', b''))
        self.assertIn(b'TZID:Custom/Season\r\n', data)
        self.assertIn(b'RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU\r\n', data)
        self.assertIn(b'RRULE:FREQ=WEEKLY;COUNT=3\r\n', data)
        with self.assertRaises(ZoneInfoNotFoundError):
            ZoneInfo('Custom/Season')

    @unittest.skipUnless(IcsCalendarStream, 'Optional ical library checks the seasonal zone.')
    def test_seasonal_zone_changes_utc_time_not_wall_time(self):
        calendar = IcsCalendarStream.calendar_from_ics(SEASONAL.read_text())
        events = calendar.timeline_tz(timezone.utc).overlapping(
            datetime(2030, 3, 1, tzinfo=timezone.utc), datetime(2030, 5, 1, tzinfo=timezone.utc))
        events = list(events)
        self.assertEqual([event.start.isoformat() for event in events],
                         ['2030-03-24T09:00:00+01:00', '2030-03-31T09:00:00+02:00',
                          '2030-04-07T09:00:00+02:00'])
        self.assertEqual([event.start.astimezone(timezone.utc).hour for event in events], [8, 7, 7])

    def test_gap_case_changes_only_the_fictional_meeting(self):
        expected = (SEASONAL.read_bytes().replace(b'20300324T090000', b'20300324T023000')
                    .replace(b'20300324T100000', b'20300324T033000')
                    .replace(b'Fictional season meeting', b'Fictional clock-change meeting'))
        self.assertEqual(GAP.read_bytes(), expected)
        self.assertNotIn(b'\n', expected.replace(b'\r\n', b''))

    @unittest.skipUnless(IcsCalendarStream, 'Optional ical library checks the gap case.')
    def test_trial_library_gap_interpretation(self):
        calendar = IcsCalendarStream.calendar_from_ics(GAP.read_text())
        events = list(calendar.timeline_tz(timezone.utc).overlapping(
            datetime(2030, 3, 1, tzinfo=timezone.utc), datetime(2030, 5, 1, tzinfo=timezone.utc)))
        # Record this version's behavior, not a universal expected interpretation.
        self.assertEqual([event.start.isoformat() for event in events],
                         ['2030-03-24T02:30:00+01:00', '2030-03-31T03:30:00+02:00',
                          '2030-04-07T02:30:00+02:00'])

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
