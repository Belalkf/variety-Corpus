# Review: formulas and displayed errors

The [Excel workbook](fictional-formula-audit.xlsx) and [Excel 97 export](fictional-formula-audit.xls) contain fictional orders, a rates sheet, seven formulas and the text ID `0042`. Their formats and formula caches differ; this is a review pair, not a byte-equivalence claim.

- [ ] Orders D2 and D3 calculate 24 and 20; D4 totals 44; D5 uses the Rates sheet and calculates 55.
- [ ] E2 says `reorder` and E3 says `ok`; those are calculated strings.
- [ ] D6 has formula `=1/0` and a calculated error in the XLS; E6 is the literal text `#DIV/0!`. They can look identical while having different kinds and contents.
- [ ] Rates B3 is text `0042`, not the number 42. A reader must not silently drop leading zeroes.
- [ ] Check each feature's stated scope, warnings and saved result against the original. The XLSX seed has formulas without cached results; the XLS export was calculated by LibreOffice.

## Compare a formula-only change

Compare the [XLSX source](fictional-formula-audit.xlsx) with the [formula-only derivative](fictional-formula-audit-changed.xlsx). Only Orders D5 changes: `=D4*'Rates'!$B$2` becomes `=D4*'Rates'!$B$2*2`; both files have empty formula caches. Check that the comparison and saved report identify the changed formula and do not claim to calculate either result.
