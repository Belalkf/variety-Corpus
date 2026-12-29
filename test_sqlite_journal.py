import sqlite3
from pathlib import Path


SAMPLE = Path(__file__).parent / 'samples/structure/field-journal.sqlite'


def test_relations_and_recorded_update():
    with sqlite3.connect(f'{SAMPLE.as_uri()}?mode=ro', uri=True) as db:
        assert db.execute('PRAGMA integrity_check').fetchone() == ('ok',)
        assert db.execute('PRAGMA foreign_key_check').fetchall() == []
        assert db.execute('SELECT id, reading_count FROM station_summary ORDER BY id').fetchall() == [
            ('0042', 2), ('0043', 1),
        ]
        assert db.execute('SELECT * FROM audit').fetchall() == [(1, 12.5, 13.0)]
        rows = db.execute('SELECT value, note, raw FROM readings ORDER BY id').fetchall()
        assert rows == [(13.0, None, b'\x00\x01\xff'), (0.0, '', b''), (None, 'pending', None)]
        assert db.execute('SELECT label FROM stations WHERE id=?', ('0042',)).fetchone() == ('محطة شمال',)
        assert db.execute("SELECT type FROM sqlite_master WHERE name='reading_change'").fetchone() == ('trigger',)
