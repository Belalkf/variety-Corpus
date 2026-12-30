# Fictional legacy XLS workbook

`workshop-documents/order-chart-rich-xls` is a LibreOffice 24.8.5.2 Excel 97 export of the original fictional corpus `workshop-documents/order-chart-rich-xlsx`. The source and derived content use this repository's [MIT NON-AI terms](../LICENSE). The XLS has an Orders sheet with stored formulas at C2 (`=B2*12`) and C3 (`=SUM(B2:B3)`), plus a Notes sheet containing text ID `0042`. The export is retained because the other XLS sample contains no formula records.

OLE stream and summary-property inspection found the workbook and standard document streams; its last author is the fictional `Workshop Reviewer` inherited from the source. It contains chart records as well as cells. This is a limited structure and metadata check, not a guarantee about all possible embedded content. SheetJS Community 0.20.3 read both formula expressions in a local experiment; that does not establish support for all BIFF formulas, security or customer packaging.
