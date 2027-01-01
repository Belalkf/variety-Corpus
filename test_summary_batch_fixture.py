"""Keep the summary batch's dates, separation and negative instruction."""
from pathlib import Path

ROOT = Path(__file__).parent / 'samples/documents-and-records'


def test_control_separator_and_empty_input_keep_their_bytes():
    text = (ROOT / 'summary-control-separator.txt').read_bytes()
    assert text == b'The planning\x1cmeeting starts at nine.\n\nThe planning meeting starts at nine.\n'
    assert (ROOT / 'empty.txt').read_bytes() == b''


def test_german_abbreviations_notice_has_three_complete_review_facts():
    text = (ROOT / 'summary-german-abbreviations.txt').read_text(encoding='utf-8')
    assert text == ('Bitte sende die Unterlagen bzw. den Antrag bis Freitag an das Serviceteam. '
                    'Die Bearbeitung dauert ca. 3 Werktage. '
                    'Persönliche Dokumente dürfen nicht in die öffentliche Rückgabebox gelegt werden.\n')


def test_fictional_batch_has_distinct_sources_and_review_facts():
    pool = (ROOT / 'summary-pool-notice.txt').read_text(encoding='utf-8')
    workshop = (ROOT / 'summary-workshop-notice-de.txt').read_text(encoding='utf-8')
    assert all(value in pool for value in ('5 June 2027', '12 June 2027', 'west desk', 'lessons must be rebooked'))
    assert all(value in workshop for value in ('12. März 2027', '19. März 2027', 'Rückgabebox', 'nie in die Rückgabebox'))
    assert 'Rückgabebox' not in pool and 'west desk' not in workshop


def test_translation_review_links_sources_and_covers_critical_meanings():
    review = (ROOT / 'notice-translation-review.md').read_text(encoding='utf-8')
    for name in ('summary-pool-notice.txt', 'summary-workshop-notice-de.txt', 'translation-context-de.txt'):
        assert f']({name})' in review and (ROOT / name).is_file()
    assert all(value in review for value in ('Leihschlüssel', 'Westschalter', '5. Juni 2027', '12. Juni 2027',
                                              'service counter', 'never into the return box',
                                              '12 March 2027', '19 March 2027', 'not the only correct wording'))
    context = (ROOT / 'translation-context-de.txt').read_text(encoding='utf-8')
    assert all(value in context for value in ('Prüfung durch das Team', 'Software', 'Studentin',
                                               'INV-2042', '1.250,50 €', 'https://example.invalid/info', '{name}'))
    assert all(value in review for value in ('review by the team', 'software is ready for testing',
                                              'student is ready for the exam', '€1,250.50', '{name}'))


def test_reverse_and_conditional_translation_review_inputs():
    context = (ROOT / 'translation-context-en.txt').read_text(encoding='utf-8')
    review = (ROOT / 'notice-translation-review.md').read_text(encoding='utf-8')
    assert all(value in context for value in ('review by the team', 'software is ready for testing',
                                               'student is ready for the exam', 'INV-2042', '$1,250.50',
                                               'https://example.invalid/info', '{name}'))
    assert '](translation-context-en.txt)' in review
    conditions = (ROOT / 'translation-conditions-en.txt').read_text(encoding='utf-8')
    checklist = (ROOT / 'translation-conditions-review.md').read_text(encoding='utf-8')
    assert all(value in conditions for value in ('Do not return', 'If the service desk is closed',
                                                  'only if', 'unless', '8 July 2027', '09:30',
                                                  '2–3 days', 'FIX-0417', 'repairs@example.invalid'))
    assert '](translation-conditions-en.txt)' in checklist
