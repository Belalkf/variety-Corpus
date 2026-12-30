"""Keep the producer notes pair and its review markup useful for testing."""

from pathlib import Path
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
ROOT = Path(__file__).parent / 'samples/workshop-documents'


class GoogleDocsNotesPairTests(unittest.TestCase):
    def test_only_one_footnote_sentence_changes(self):
        with ZipFile(ROOT / 'google-docs-review-notes.docx') as before, \
                ZipFile(ROOT / 'google-docs-review-notes-changed.docx') as after:
            self.assertEqual(before.namelist(), after.namelist())
            changed = [name for name in before.namelist() if before.read(name) != after.read(name)]
            self.assertEqual(changed, ['word/footnotes.xml'])
            old = b'A footnote sits at the bottom of the page that references it.'
            new = b'A footnote is shown at the bottom of the page that references it.'
            self.assertEqual(before.read(changed[0]).count(old), 1)
            self.assertEqual(before.read(changed[0]).replace(old, new), after.read(changed[0]))
            document = ET.fromstring(before.read('word/document.xml'))
            notes = ET.fromstring(before.read('word/footnotes.xml'))
            refs = [node.get(W + 'id') for node in document.iter(W + 'footnoteReference')]
            ids = [node.get(W + 'id') for node in notes.iter(W + 'footnote')]
            self.assertEqual(refs, ['0', '1'])
            self.assertEqual(ids, refs)
            self.assertEqual(len(list(document.iter(W + 'ins'))), 1)
            self.assertIn('word/comments.xml', before.namelist())


    def test_only_text_inside_one_tracked_insertion_changes(self):
        with ZipFile(ROOT / 'google-docs-review-notes.docx') as before, \
                ZipFile(ROOT / 'google-docs-review-insertion-changed.docx') as after:
            self.assertEqual(before.namelist(), after.namelist())
            changed = [name for name in before.namelist() if before.read(name) != after.read(name)]
            self.assertEqual(changed, ['word/document.xml'])
            old = b'Should this sentence say more?'
            new = b'Should this sentence explain the date?'
            data = before.read(changed[0])
            self.assertEqual(data.count(old), 1)
            self.assertEqual(data.replace(old, new), after.read(changed[0]))
            insertion = list(ET.fromstring(data).iter(W + 'ins'))
            self.assertEqual(len(insertion), 1)
            self.assertEqual(''.join(n.text or '' for n in insertion[0].iter(W + 't')), old.decode())


if __name__ == '__main__':
    unittest.main()
