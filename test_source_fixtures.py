import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).parent / 'samples/developer-text'


def test_source_files_contain_distinct_contexts():
    css = (ROOT / 'field-styles.css').read_text(encoding='utf-8')
    assert '/* Fictional CSS:' in css
    assert '--field-label: "brace } and colon:' in css
    assert '@media' in css and '@supports' in css
    assert 'linear-gradient' in css and ':hover' in css
    module = (ROOT / 'field-module.mjs').read_text(encoding='utf-8')
    assert 'https://example.invalid/a//b' in module
    assert '/* The words export and const' in module
    assert '${value ??' in module
    assert 'module.exports' in (ROOT / 'field-module.cjs').read_text()
    assert 'set -l label $argv[1]' in (ROOT / 'field-command.fish').read_text()
    env = (ROOT / 'fictional.env').read_text(encoding='utf-8')
    assert 'example.invalid' in env and 'العربية' in env and 'DEMO_EMPTY=' in env


@pytest.mark.skipif(not shutil.which('node'), reason='Node is not installed')
@pytest.mark.parametrize('name', ['field-module.mjs', 'field-module.cjs'])
def test_javascript_syntax(name):
    subprocess.run([shutil.which('node'), '--check', str(ROOT / name)], check=True,
                   capture_output=True, timeout=10)


@pytest.mark.skipif(not shutil.which('fish'), reason='Fish is not installed')
def test_fish_syntax():
    subprocess.run([shutil.which('fish'), '--no-execute', str(ROOT / 'field-command.fish')],
                   check=True, capture_output=True, timeout=10)
