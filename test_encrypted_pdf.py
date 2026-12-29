from pathlib import Path

import pytest


pikepdf = pytest.importorskip('pikepdf')
FOLDER = Path(__file__).parent / 'samples/documents-and-records'


def test_user_password_is_required():
    path = FOLDER / 'fictional-password.pdf'
    with pytest.raises(pikepdf.PasswordError):
        pikepdf.open(path, password='wrong')
    with pikepdf.open(path, password='reader') as pdf:
        assert pdf.is_encrypted
        assert len(pdf.pages) == 2
        assert len(pdf.Root.AcroForm.Fields) > 0
        assert str(pdf.docinfo.Author) == 'Variety Corpus'
        assert str(pdf.docinfo.Creator) == 'anonymous'
        assert not pdf.allow.extract
        assert not pdf.allow.modify_form


def test_empty_user_password_keeps_encryption_and_permissions():
    path = FOLDER / 'fictional-owner-only.pdf'
    with pikepdf.open(path) as pdf:
        assert pdf.is_encrypted
        assert len(pdf.pages) == 2
        assert len(pdf.Root.AcroForm.Fields) > 0
        assert str(pdf.docinfo.Author) == 'Variety Corpus'
        assert str(pdf.docinfo.Creator) == 'anonymous'
        assert not pdf.allow.extract
        assert not pdf.allow.modify_form
    with pikepdf.open(path, password='owner') as pdf:
        assert pdf.is_encrypted
        assert pdf.owner_password_matched
