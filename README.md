# Variety Corpus

Small test files for preview, import, metadata and conversion checks. The samples cover different structures, such as a recurring calendar event, a notebook with saved output, a CMYK JPEG, a fictional GPS-tagged JPEG, an animated WebP and a video with two audio tracks.

Use [catalog.tsv](catalog.tsv) to choose an input by its stable ID and structure. It lists each source and license notice. Work on a copy when your test writes to a file.

| Folder | Examples |
| --- | --- |
| [Ambiguous TS](samples/ambiguous-ts) | TypeScript source and MPEG transport video with the same extension |
| [Developer text](samples/developer-text) | CSS, JavaScript, Fish, fictional environment settings, JSONC, JSON5, reStructuredText, LaTeX, BibTeX and Java properties |
| [Structure](samples/structure) | HTML and XHTML, related HTML reports, related JSON, YAML and XML states, a JSON Lines event stream, mixed-value NDJSON, GeoJSON with a polygon hole, calendars, Python, notebooks with rich output and errors, related SQL tables with an audit trigger, mixed ZIP storage, misnamed and truncated images and PDFs, and media |
| [Extended](samples/extended) | MIME mail with an inline image and a Unicode attachment name, calendar alarm, vCard 3 and a two-contact vCard 4, SVG, AVIF, animated GIF, PNG and WebP, a 17.1 MP one-pixel image pair, multi-size ICO, mixed-page TIFF, multi-page QR TIFF and PDF, repeated and reversed-word comparison pairs, tagged audio, WebM and MOV, and a real portrait video with non-square pixels |
| [Containers and config](samples/containers-and-config) | AVI, M4V, Matroska with subtitles, WMV, INI, TOML and a multiline log |
| [Documents and records](samples/documents-and-records) | Mixed Markdown, a paired preview checklist and UTF-8 BOM notes, fillable, encrypted, minimal and image-only scanned PDF, OpenDocument, mixed UTF-16 line endings, a repeated-word DOCX pair, sparse and repeated workbooks, formula-prefix CSV variants, and table and JSON Lines edge cases |
| [Workshop documents](samples/workshop-documents) | Writer and Word edits, Calc and Excel tables, PPTX and ODP slides with notes, and a PPTX pair differing only in one speaker note |
| [Legacy Office exports](samples/legacy-office) | WordPerfect 6.1 RTF and LibreOffice 7 exports with ODF 1.3 metadata |
| [HTML recovery](samples/html-recovery) | Malformed links, implied list-item endings and misplaced text in a table |

After cloning or extracting the repository, verify catalog fields, IDs, hashes and notice paths from the repository root. It rejects symbolic links inside the sample tree and in notice paths. It cannot decide whether a license claim or privacy review is correct.

A limited metadata check on 30 December 2026 examined selected Pillow-readable image tags, PDF author and catalog attachment fields, Office core creator fields and FFprobe media tags. The values inspected were fictional, generic or software names, except the public creation time in the sunrise video. This does not cover all embedded content, media or Git history and is not a complete privacy audit.

```sh
python3 verify.py
```

Finder may create `.DS_Store` files while browsing. The check ignores these unless they are listed as samples; Git ignores them by default. Other unlisted files still fail the check.

The catalog covers selected structures. When adding a sample, record the gap it covers and keep its source URL, license notice, stable ID and SHA-256. Use fictional content or check that the source grants permission to share the file and its contents.

On 30 December 2026, the independent `icalendar` 6.3.2 parser read all four calendar samples, including the moved instance and alarm. It also read two events made by Treaner source `df49e52f1`, preserving Arabic text, escaped characters, line folds, the exclusive all-day end and Berlin's UTC time. Separately, `recurring-ical-events` 3.10.3 expanded the zoned sample to the three expected dates, including the moved event, exclusion and clock change. This did not test an installed calendar app or recurrence in Treaner.

The field-observations JSON and YAML have the same values; the YAML also uses an alias. The changed JSON alters one nested amount. Their large integer is above JavaScript's safe integer range, so a tool must not silently round it.
On 30 December 2026, Treaner source `0a43c38ac` streamed and saved the JSON with its exact large integer, quoted leading zeros and Arabic text; it explicitly refused the YAML anchor. Both inputs stayed unchanged. This checks the source extraction worker, not the installed interface.
The field-readings XML pair uses different prefixes for the same namespaces; a third file changes one value. The source also contains mixed text and CDATA.
A fourth file changes only an XML comment and processing instruction. Source `1093d9b35` and Dev worker `bcc2cbd90f5a` reported no data changes without a saved warning. A separate [source fix](https://github.com/Belalkf/treaner/tree/codex/xml-comparison-scope-20261230) warns in review and reports; it does not yet compare that markup. Installed UI remains unverified.
The YAML comment pair changes only a trailing comment and keeps hash signs inside quoted and block text. Baseline source and Dev worker reported zero data changes without a saved warning. The same [source fix](https://github.com/Belalkf/treaner/tree/codex/xml-comparison-scope-20261230) warns in review and reports; YAML comment changes are not yet compared. Installed UI remains unverified.
Three additional YAML pairs isolate comments alone, after a root scalar and after the document-end marker. Source `df49e52f1` reported zero data changes and included the limitation in review, HTML and JSON for each; it did not compare the changed comments.

The Markdown checklist pair changes one table value, one task state and one code line.

The fictional HTML field-report pair changes a table row, status, list item and escaped XML example. On 30 December 2026, Treaner Tools source at `2bac4435a` (with an unrelated Combine edit in its checkout) reported all four changes and saved a report warning that layout, link addresses and external content are outside the comparison. The input hashes stayed unchanged; browser rendering and the installed interface were not checked.

Dev worker `139b548d2` searched those reports together without a model: it cited each version's different table row, found their Arabic station label, and cited the later report for its added list item. The three saved reports reopened. A separate search for a word found only inside the first report's HTML template returned no passage; a later visible-text search succeeded. Inputs stayed unchanged. This does not establish model-answer quality or an attended UI journey.

`structure/field-report-link-changed` changes only one internal link target from the earlier report. The same source command reported zero changed text groups and warned that link addresses are excluded. This checks an explicit limitation, not link comparison.

`structure/field-report-hidden-content` adds fictional text hidden by an internal CSS rule and different text marked with the HTML `hidden` attribute. Treaner's source Ask reader included the CSS-hidden text and skipped the `hidden` text. It does not load stylesheets; a [source fix](https://github.com/Belalkf/treaner/tree/codex/html-css-hidden-notice-20261230) makes this inclusion explicit in English and German search reports and text-copy warnings. This checks the source worker, not a browser or installed interface.

The fictional `documents/summary-pool-notice` and `documents/summary-workshop-notice-de` are the English and German inputs from Treaner's real-model tests. On 30 December 2026, Dev `139b548d2` produced and saved a separate local-model result for each in one batch. The checked dates and instructions stayed with the right source, including the German negation. The English wording was awkward and the German result largely repeated its input; this is not a general quality or installed-interface check.

The same Dev worker searched both inputs together for `west desk` and `Rückgabebox`, cited the relevant source in each search and saved reports that reopened with those passages. A separate local-model Ask check returned the English key instruction with its source, declined a missing price despite a related passage, and showed the relevant German battery passage but could not produce a checked short answer. Input hashes stayed unchanged. This is limited evidence for these questions, not a general model-quality or visible-interface check.

The `workshop-documents/order-chart-rich-xlsx` and `workshop-documents/order-chart-count-changed` pair changes the quantity at Orders B2 from 2 to 3. Its two formula caches and chart caches are updated; the formulas and other package parts stay unchanged. On 30 December 2026, Treaner source `74869c361` reported all three cell changes, saved and reopened English and German reports, and stopped without a new report when cancelled. Hidden WebKit with the Dev `139b548d2` page and worker also reviewed B2 and saved reports containing all three cells in both languages, using injected file pickers. It does not compare the chart itself or calculate formulas. An attended interface check remains open.

The `workshop-documents/order-chart-color-changed` partner changes only a chart series color. Treaner source `139b548d2` found no checked cell changes and disclosed that charts are not compared, but its result heading said only "No differences found". A [source fix](https://github.com/Belalkf/treaner/tree/codex/workbook-zero-scope-20261230) qualifies the heading and saved report in English and German; hidden source WebKit checked both with injected file pickers. It does not compare charts; the installed interface remains unverified.

On 30 December 2026, Treaner source `74869c361` converted `extended/fictional-field-reply` to TXT and Markdown, preserving Arabic and attachment names with a German limitation note; it did not copy attachment content. Cancellation made no copy and the source stayed unchanged. The Dev worker `bcc2cbd90f5a` returned the same preview text and warning; the installed interface was not checked.

The Google Docs producer cases have a tracked insertion, two referenced footnotes and a comment. One derivative changes a footnote sentence; another changes text inside the tracked insertion. Treaner source `0a43c38ac` and Dev worker `bcc2cbd90f5a` reported both changes and warned that note positions and tracked changes may be incomplete. The Treaner Tools source command at `af4124620` also saved reports with both changes and those warnings; a missing input returned an error without another report. The installed interface was not checked. The upstream project sanitized author metadata and replaced its text after Google Docs saved the markup. See the [fixture notice](notices/portone-docx-producer.md) for its source and terms.

The workshop PPTX pair changes one speaker note; all other ZIP members, including slide content, are byte-identical. On 30 December 2026, Treaner's source and local Dev bundle workers reported zero changed text groups and warned that speaker notes were excluded. The Dev executable SHA-256 began `bcc2cbd90f5a`; installed-app and visible UI behavior remain unverified.

On 30 December 2026, Treaner's source table writer added an apostrophe to `documents-and-records/formula-like-cell`. LibreOffice 24.8.5.2 opened the value as text, kept it when saving CSV and reopened it as text. This does not establish Excel behavior.

For `documents-and-records/formula-prefix-variants`, the source writer saved all 16 rows and the same LibreOffice version opened none as formulas. Its default import changed `0042` to the number `42` and changed a CR inside one cell to LF. The CSV source and Treaner copy kept those original characters; other spreadsheet apps and import settings may differ.

On 30 December 2026, Treaner source `b4106c59c` and Dev worker `bcc2cbd90f5a` skipped both `structure/multi-track` (two audio tracks) and `containers-and-config/signal-caption` (a subtitle track). They warned that extra tracks would be lost, saved no copies and left the inputs unchanged. This is safe refusal, not multi-track compression. The worker sends the reason in English; a [source Web fix](https://github.com/Belalkf/treaner/tree/codex/media-track-warning-de-20261230) translates it for German. The current Dev interface and Quick remain unverified.

The silent variable-frame-rate MP4 is a generated test pattern, not a camera recording. Its 315 video packets use three presentation intervals: 1/30, 1/15 and 1/60 second. It tests timing rather than audio. At 1 Mbit/s, Treaner source `1093d9b35` and Dev worker `bcc2cbd90f5a` each saved a 1,209,008-byte copy from the 2,324,548-byte input. All 315 decoded presentation times matched, and neither copy added audio. Three 480-pixel sampled frames had mean per-channel differences below 0.73/255; this is not a full visual or installed-interface check.

The synthetic `extended/vfr-impulse-audio` combines that pattern with the corpus's non-musical stereo signal. The opposing channels can cancel if mixed to mono. At 1 Mbit/s, source `83a0a4c9c` and Dev worker `bcc2cbd90f5a` each saved a 1,291,230-byte copy of the 2,406,782-byte input. All 315 video presentation times and 423 audio packet times matched; aligned decoded stereo correlation was 1.0, and the original stayed unchanged. FFmpeg tools were used on both sides. This is not a natural phone recording or installed UI check.

The generated `extended/hdr10-test-pattern` is silent AV1 with 10-bit HDR signals, not natural footage. Source `df49e52f1` and Dev worker `bcc2cbd90f5a` skipped it because of its color or picture format, saved no copies and kept the original. This is safe refusal, not HDR compression; installed UI remains unverified.

`extended/garip-islands-boat` shows a real sea scene and has HLG/BT.2020 signals, but the published file was transcoded with HandBrake. Source `8197618f8` and Dev worker `bcc2cbd90f5a` safely skipped it, kept the original and made no copy. A [source change](https://github.com/Belalkf/treaner/tree/codex/media-track-warning-de-20261230) names HDR or wide color in the reason; HDR compression, installed UI and full visual quality remain unverified.

The generated `extended/rotated-90-test-pattern` simulates phone rotation with a display matrix and mono audio; it is not phone footage. At 1 Mbit/s, source `fa792b375` and Dev worker `bcc2cbd90f5a` saved portrait copies with 300 matching video presentation times and audio whose aligned decoded correlation was 1.0; the input stayed unchanged. A sampled 360-pixel frame had mean channel differences below 0.94/255. FFmpeg tools were used on both sides; full visual quality and installed UI remain unverified.

The generated `extended/truncated-video` has a readable index but is deliberately cut short; it is not naturally damaged footage. Source `fa792b375` and Dev worker `bcc2cbd90f5a` failed without creating a copy and kept the input. This checks one incomplete file, not all video damage or installed UI.

A Treaner Tools batch containing `extended/vfr-impulse-audio` and `extended/truncated-video` saved the first and failed the second. Its earlier command returned exit code 0 for that partial result. A separate [source fix](https://github.com/Belalkf/treaner/tree/codex/media-track-warning-de-20261230) returns exit code 1 and `complete: false` while keeping the successful copy. The installed tool remains unverified.

The generated `extended/truncated-photo` has a readable JPEG header but cannot be fully decoded. Source `f69b3f26c` and Dev worker `bcc2cbd90f5a` failed without a copy and kept the input, but exposed a technical decoder error. A separate [source fix](https://github.com/Belalkf/treaner/tree/codex/media-track-warning-de-20261230) gives a plain-language explanation. This checks one artificial damage case, not installed UI or all damaged photos.

The portrait video has non-square pixels. On 30 December 2026, Treaner's older source worker and the local Dev bundle worker skipped it with a clear message and kept the original. A separate [source change](https://github.com/Belalkf/treaner/tree/codex/media-pixel-aspect-20261230) saved a smaller copy at 1 Mbit/s with the same display shape. That change is not in the checked Dev bundle; installed-app and visible UI behavior remain unverified.

On 30 December 2026, source worker `df49e52f1` saved a smaller copy of `structure/rotated-exif` with the same displayed dimensions and kept the original. It skipped `structure/cmyk-chart`, `extended/depth-labels`, `extended/mixed-pages`, `extended/motion-bars` and the already-small `structure/indexed-alpha` with reasons, leaving all originals unchanged. This checks automatic compression only, not full color accuracy, other settings or installed UI. A separate [Web source change](https://github.com/Belalkf/treaner/tree/codex/media-track-warning-de-20261230) translates the observed skip reasons into German.

The fictional `structure/transparent-dashboard` covers a larger PNG with transparent, translucent and opaque pixels. Source worker `df49e52f1` saved an automatic WebP copy of 9,232 bytes from the 28,309-byte input, keeping dimensions and every alpha value; choosing JPEG produced a safe refusal without a copy. The input hash stayed unchanged. Color fidelity, installed UI and other settings remain unverified.

For `extended/fictional-gps`, source `df49e52f1` and Dev worker `bcc2cbd90f5a` saved a smaller copy without the input's fictional GPS and camera EXIF, but did not warn. Both kept the original. A separate [source fix](https://github.com/Belalkf/treaner/tree/codex/media-track-warning-de-20261230) warns before ordinary photo compression and in saved results; it does not preserve those EXIF fields. Installed UI remains unverified.

The fictional `extended/srgb-field-chart` has a generated sRGB ICC profile and 300 dpi print density. Source `90973f5ea` and Dev worker `bcc2cbd90f5a` saved smaller copies with matching dimensions, ICC bytes and reported density, leaving the input unchanged. This does not establish visual color fidelity, other profiles or installed UI behavior.

The two `extended/pcm-impulse` WAV files contain the same synthetic, non-musical 24-bit stereo test signal; one adds a fictional RIFF title. Source `90973f5ea` and Dev worker `bcc2cbd90f5a` saved a 68,510-byte FLAC copy of the plain 576,044-byte file; independently decoded PCM matched exactly. Both safely skipped the metadata-bearing file and kept the originals. This checks one synthetic signal, not real recordings or installed UI.

The two encrypted PDFs use the fictional owner password `owner`. One needs user password `reader`; the other opens without one but still has restrictions. They are test files, not private documents.

Project fixtures use the [MIT NON-AI license](LICENSE). Earlier releases keep their original MIT terms. The [license template](LICENSE-TEMPLATE) keeps its author's notice. The html5lib fragments keep their [upstream MIT notice](notices/html5lib-tests-LICENSE.txt).
The Open Preservation Foundation samples keep their [CC0 1.0 dedication](notices/openpreserve-cc0.md). The [synthetic QR pages](notices/qr-synthetic-cc0.md), [PDF input cases](notices/pdf-edge-synthetic-cc0.md), [tables](notices/table-synthetic-cc0.md) and [wording text](notices/wording-synthetic-cc0.md) are also CC0; the DOCX template keeps its MIT licence.
The World Bank workbook keeps its [attribution and dataset terms](notices/world-bank-country-groups.md).
The [synthetic workbook notice](notices/workbook-synthetic-cc0.md) covers fictional CC0 data, the openpyxl MIT theme and the expansion size of the larger examples.

The fictional two-page scanned invoice has no text layer. Its [recipe](recipes/scanned-invoice.py) draws text into images; the [font note](notices/aileron-raster-text.md) records its source. On 30 December 2026, hidden WebKit with the Dev `139b548d2` page and worker used locally installed Tesseract to read both pages. English and German interface checks saved text and a report with both page numbers and the original hash; the test checked one identifier per page and their order. File choice and review approval were simulated. Full transcription accuracy and an attended interface check remain open.

`documents/german-mixed-ocr` has a selectable English cover and an image-only German page with umlauts. Its [recipe](recipes/german-mixed-ocr.py) and [font notice](notices/german-mixed-ocr.md) describe how it was made. On 30 December 2026, hidden WebKit with the Dev `139b548d2` page and worker used local Apple Vision to read the German page exactly. A second check read both pages, preserved the selectable text on page 1 and identified OCR on page 2 in the saved report. The test simulated file choice and review approval; an attended check remains open.

`documents/german-same-page-ocr` combines that same selectable text and German image on one page. Its [recipe](recipes/german-same-page-ocr.py) uses the recorded two-page fixture; the visible layout, selectable text and image bytes were checked. In hidden WebKit with Dev `139b548d2`, normal OCR declined because the page had selectable text; choosing OCR for every page with local Apple Vision saved both text regions. The German notice appeared in English in that Dev build. A [source fix](https://github.com/Belalkf/treaner/tree/codex/ocr-selectable-notice-de-20261230) translates it and was checked through refusal and recovery in hidden WebKit. File choice and review approval were simulated; an attended check remains open.
