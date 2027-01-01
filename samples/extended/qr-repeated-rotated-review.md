# Repeated and rotated QR codes

Open [the image](qr-repeated-rotated.png) in a QR reader. It contains six separate codes in two rows of three. Three codes contain the same text, but they are separate results.

| Position | Expected text | Orientation |
| --- | --- | --- |
| Top left | `Treaner repeated 42` | 0° |
| Top middle | `Treaner repeated 42` | 90° |
| Top right | `Treaner rotated 90` | 90° |
| Bottom left | `Treaner repeated 42` | 180° |
| Bottom middle | `Grüße aus Köln` | 270° |
| Bottom right | `https://example.test/qr?x=1&y=two` | 0° |

Check that all six are listed, including all three repeated texts, and that the link keeps its query. The link is fictional; do not open it. This synthetic image does not show whether a camera can read printed, damaged or distant codes.
