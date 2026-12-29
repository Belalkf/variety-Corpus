import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).parent / 'samples/developer-text'


def test_css_contains_distinct_source_contexts():
    text = (ROOT / 'field-styles.css').read_text(encoding='utf-8')
    assert '/* Fictional CSS:' in text
    assert '--field-label: "brace } and colon:' in text
    assert '@media' in text and '@supports' in text
    assert 'linear-gradient' in text and ':hover' in text


def test_module_is_valid_when_node_is_available():
    node = shutil.which('node')
    if node:
        subprocess.run([node, '--check', str(ROOT / 'field-module.mjs')], check=True,
                       capture_output=True, timeout=10)
    text = (ROOT / 'field-module.mjs').read_text(encoding='utf-8')
    assert 'https://example.invalid/a//b' in text
    assert '/* The words export and const' in text
    assert '${value ??' in text
