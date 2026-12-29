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


def test_extra_source_formats():
    cjs = ROOT / 'field-module.cjs'
    fish = ROOT / 'field-command.fish'
    node = shutil.which('node')
    if node:
        subprocess.run([node, '--check', str(cjs)], check=True, capture_output=True, timeout=10)
    fish_binary = shutil.which('fish')
    if fish_binary:
        subprocess.run([fish_binary, '--no-execute', str(fish)], check=True, capture_output=True, timeout=10)
    assert 'module.exports' in cjs.read_text()
    assert 'set -l label $argv[1]' in fish.read_text()
    env = (ROOT / 'fictional.env').read_text(encoding='utf-8')
    assert 'example.invalid' in env and 'العربية' in env and 'DEMO_EMPTY=' in env
