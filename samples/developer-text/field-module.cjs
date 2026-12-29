// A fictional CommonJS module for source display; corpus checks do not run it.
function formatReading(label, value) {
  const shown = value == null ? 'unknown' : String(value);
  return `${label}: ${shown}`;
}
module.exports = { formatReading };
