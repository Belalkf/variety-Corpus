"""Keep the YAML comment case separate from hash signs in data."""

from pathlib import Path
import unittest


class YamlCommentFixtureTests(unittest.TestCase):
    def test_only_the_trailing_comment_changes(self):
        root = Path(__file__).parent / 'samples/structure'
        before = (root / 'yaml-comment-before.yaml').read_bytes()
        after = (root / 'yaml-comment-after.yaml').read_bytes()
        old, new = b'# measured before review', b'# checked after review'
        self.assertEqual(before.count(old), 1)
        self.assertEqual(before.replace(old, new), after)
        self.assertIn(b'"Sample #1"', before)
        self.assertIn(b'  # This line is data, not a comment.', before)


if __name__ == '__main__':
    unittest.main()
