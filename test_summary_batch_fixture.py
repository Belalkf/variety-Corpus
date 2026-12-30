"""Keep the summary batch's dates, separation and negative instruction."""
from pathlib import Path

ROOT = Path(__file__).parent / 'samples/documents-and-records'


def test_fictional_batch_has_distinct_sources_and_review_facts():
    pool = (ROOT / 'summary-pool-notice.txt').read_text(encoding='utf-8')
    workshop = (ROOT / 'summary-workshop-notice-de.txt').read_text(encoding='utf-8')
    assert all(value in pool for value in ('5 June 2027', '12 June 2027', 'west desk', 'lessons must be rebooked'))
    assert all(value in workshop for value in ('12. März 2027', '19. März 2027', 'Rückgabebox', 'nie in die Rückgabebox'))
    assert 'Rückgabebox' not in pool and 'west desk' not in workshop
