import csv
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


SOURCE = Path(__file__).parent


def make_corpus(root):
    root.mkdir()
    shutil.copy(SOURCE / 'verify.py', root)
    (root / 'samples').mkdir()
    (root / 'notices').mkdir()
    (root / 'LICENSE').write_text('fictional notice')
    sample = root / 'samples' / 'case.txt'
    sample.write_text('fictional content')
    digest = hashlib.sha256(sample.read_bytes()).hexdigest()
    fields = ['id', 'path', 'sha256', 'size', 'structure', 'rights', 'notice', 'provenance', 'upstream']
    with (root / 'catalog.tsv').open('w', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(fields)
        writer.writerow(['case', 'samples/case.txt', digest, sample.stat().st_size,
                         'text', 'MIT NON-AI', 'LICENSE', 'fictional', '—'])
    (root / 'SHA256SUMS').write_text(f'{digest}  samples/case.txt\n')


def run(root):
    return subprocess.run([sys.executable, str(root / 'verify.py')], capture_output=True, text=True)


def test_verifier_rejects_symlinked_samples_and_notices():
    with TemporaryDirectory(prefix='variety-links-') as directory:
        root = Path(directory) / 'corpus'
        make_corpus(root)
        assert run(root).returncode == 0
        sample = root / 'samples' / 'case.txt'
        outside = Path(directory) / 'outside.txt'
        outside.write_bytes(sample.read_bytes())
        sample.unlink()
        sample.symlink_to(outside)
        assert run(root).returncode != 0
        sample.unlink()
        sample.write_bytes(outside.read_bytes())
        (root / 'samples' / 'linked-dir').symlink_to(outside.parent, target_is_directory=True)
        assert run(root).returncode != 0
        (root / 'samples' / 'linked-dir').unlink()
        license_file = root / 'LICENSE'
        license_file.unlink()
        license_file.symlink_to(outside)
        assert run(root).returncode != 0
