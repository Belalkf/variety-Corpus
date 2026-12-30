# Review: spreadsheet error or text

These fictional workbooks display the same characters in Results B2:

- [Earlier: spreadsheet error](workbook-result-error.xlsx)
- [Later: literal text](workbook-result-text.xlsx)

Use the two files as a pair. The cell above B2 is a header; A2 contains `Pump`. Do not change the originals.

## Compare workbooks

- [ ] Select the error workbook as Earlier and the text workbook as Later, then compare values and formulas.
- [ ] The review identifies Results B2 as a change and labels Earlier as an error and Later as text, even though both display `#DIV/0!`.
- [ ] Save and reopen the report. It contains the address and both labels. Reverse the files to check that the labels reverse.

## Extract spreadsheet text

- [ ] Select the error workbook and review Results A1:B2. The text includes `B2: "#DIV/0!"` and warns that error values become text and their cell type is not retained.
- [ ] Save and reopen the text copy. The warning remains. Review A1 alone and confirm the warning is absent because B2 was not selected.
- [ ] Repeat with the literal-text workbook. Its B2 text is the same, but the error warning is absent.

## Ask about text

- [ ] Search each workbook for `DIV`. The evidence points to Results B2 and includes `#DIV/0!`.
- [ ] The evidence and saved search report explain that spreadsheet error cell types are not retained in search results. The cited text alone cannot tell which file contains an error.

These checks cover this fictional pair, not every workbook or formula error. Source-worker tests do not establish an installed-app or physical-interface check. Review the original workbook when the cell type matters.
