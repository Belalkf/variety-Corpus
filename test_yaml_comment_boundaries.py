"""Keep comment boundary pairs distinct while their YAML values match."""
from pathlib import Path
import unittest

try:
    import yaml
except ImportError:
    yaml = None


@unittest.skipUnless(yaml, 'Install PyYAML to inspect the fixture values.')
class YamlCommentBoundaryTests(unittest.TestCase):
    def test_pairs_change_only_the_comment(self):
        root = Path(__file__).parent / 'samples/structure'
        for stem in ('yaml-comment-only', 'yaml-scalar-comment', 'yaml-end-comment'):
            with self.subTest(stem=stem):
                before = (root / f'{stem}-before.yaml').read_text()
                after = (root / f'{stem}-after.yaml').read_text()
                self.assertEqual(before.replace('first review note', 'second review note'), after)
                self.assertEqual(yaml.safe_load(before), yaml.safe_load(after))


if __name__ == '__main__':
    unittest.main()
