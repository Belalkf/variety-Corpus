# Review a recurring calendar with a moved event

Open [the fictional iCalendar file](zoned-recurring-moved.ics) as a preview. Its one-hour weekly event is in Europe/Berlin and crosses the 2030 daylight-saving change. The file uses a time-zone definition, a recurrence rule, an excluded occurrence and a separate component that moves one occurrence. All names and identifiers are fictional.

A calendar view that expands this file should show these three occurrences:

| Local date and time | UTC | Reason |
| --- | --- | --- |
| Monday 25 March, 09:00–10:00 CET | 08:00–09:00 | First weekly occurrence. |
| Tuesday 2 April, 12:15–13:15 CEST | 10:15–11:15 | The Monday 1 April 09:00 occurrence is moved here. |
| Monday 15 April, 09:00–10:00 CEST | 07:00–08:00 | The fourth weekly occurrence. |

There should be no separate occurrence on Monday 1 April at 09:00, because it was moved. Monday 8 April at 09:00 is excluded. The four-instance rule does not add a replacement week for the excluded instance. A viewer may show times in your own time zone; compare the UTC column when needed.

The tested Treaner Web source preview currently shows the literal ICS text. That is useful for inspecting `RRULE`, `EXDATE` and `RECURRENCE-ID`, but it is not an expanded calendar view. The installed app and Finder Space-bar journey have not been verified with this file. Avoid importing the test event into a real calendar merely to check a preview.

The intended result follows [RFC 5545](https://www.rfc-editor.org/rfc/rfc5545): an exclusion removes a generated occurrence, and `RECURRENCE-ID` identifies the original instance that was moved. This guide describes this fixture; calendar implementations can differ on unsupported or malformed inputs.
