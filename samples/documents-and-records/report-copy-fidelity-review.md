# Review: copying a fictional report

The [source report](report-copy-fidelity.txt) is original fictional text for testing saved reports. It does not describe a real price, person or location.

- [ ] After `Price` there are two ordinary spaces before `42`; the next line starts with two ordinary spaces. Compare the saved text as bytes, not just by looking at it.
- [ ] The formula uses multiplication `×` and not-equal `≠`. The symbol line contains U+1D11E as a character, not a musical score. German accents and Arabic text are also present.
- [ ] Save the same reviewed report as Markdown and compare its UTF-8 bytes with the reviewed text. Check the original file's hash before and after.
- [ ] Save as PDF when offered. Check the displayed result and copy text using each reader being evaluated. A correct copy in one reader does not prove that another reader preserves the same spaces, symbols or reading order. If the application refuses an unsafe PDF, check that it clearly offers a text alternative and keeps the original.

This input tests a few known cases. It cannot prove general language, font, accessibility or PDF compatibility.
