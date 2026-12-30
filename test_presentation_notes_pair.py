"""Keep the presentation pair different only in one speaker note."""

from pathlib import Path
from zipfile import ZipFile
import unittest


class PresentationNotesPairTests(unittest.TestCase):
    def test_only_one_notes_member_changes(self):
        root = Path(__file__).parent / 'samples/workshop-documents'
        part = 'ppt/notesSlides/notesSlide2.xml'
        with ZipFile(root / 'workshop-briefing.pptx') as before, \
                ZipFile(root / 'workshop-briefing-notes-updated.pptx') as after:
            self.assertEqual(before.namelist(), after.namelist())
            changed = [name for name in before.namelist() if before.read(name) != after.read(name)]
            self.assertEqual(changed, [part])
            old = b'Leave the spare cable on the shelf.'
            new = b'Leave the spare cable in the cabinet.'
            self.assertEqual(before.read(part).count(old), 1)
            self.assertEqual(before.read(part).replace(old, new), after.read(part))


if __name__ == '__main__':
    unittest.main()
