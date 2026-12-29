"""Check related JSON and YAML inputs and exact scalar types."""
import json
from pathlib import Path
import unittest

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parent / 'samples/structure'


class StructuredFixtureTests(unittest.TestCase):
    def test_json_states_differ_only_in_one_nested_value(self):
        before = json.loads((ROOT / 'field-observations.json').read_text(encoding='utf-8'))
        after = json.loads((ROOT / 'field-observations-changed.json').read_text(encoding='utf-8'))
        self.assertEqual(before['readings'][0]['amount'], 12)
        self.assertEqual(after['readings'][0]['amount'], 13)
        after['readings'][0]['amount'] = 12
        self.assertEqual(before, after)
        self.assertEqual(before['large_integer'], 9007199254740993)
        self.assertEqual(before['quoted_number'], '0042')
        self.assertEqual(before['quoted_boolean'], 'on')
        self.assertEqual(before['date_text'], '2026-03-08')
        self.assertEqual(before['notes'], 'First line\nSecond: A & B\n')
        self.assertIs(before['active'], True)
        self.assertIsNone(before['maintenance'])

    @unittest.skipIf(yaml is None, 'PyYAML is needed to check the YAML graph')
    def test_yaml_matches_json_and_keeps_its_alias(self):
        expected = json.loads((ROOT / 'field-observations.json').read_text(encoding='utf-8'))
        actual = yaml.safe_load((ROOT / 'field-observations.yaml').read_text(encoding='utf-8'))
        self.assertEqual(actual, expected)
        self.assertIs(actual['defaults'], actual['backup'])
        self.assertIs(type(actual['large_integer']), int)
        self.assertIs(type(actual['date_text']), str)
        self.assertIs(type(actual['quoted_boolean']), str)


if __name__ == '__main__':
    unittest.main()
