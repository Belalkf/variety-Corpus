// A fictional module for source display; it is not run by the corpus tests.
export function describeReading(value, label = 'North') {
  const urlLike = 'https://example.invalid/a//b';
  const slashPattern = /a\/\/b/giu;
  const note = `Station ${label}: ${value ?? 'unknown'}`;
  const options = { value, label, urlLike };
  /* The words export and const are comments here. */
  return { ...options, note, valid: slashPattern.test('a//b') && value >= 0 };
}
