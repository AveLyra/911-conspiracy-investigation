# FEMA-hosted Appendix D: two files with different page coverage

## Observation

On December 9, 2026, two public FEMA-hosted files were downloaded independently:

- [`fema403_apd_x.pdf`](https://www.fema.gov/pdf/library/fema403_apd_x.pdf): **14 PDF pages**, SHA-256 `315062f7fdf5495f4fe7a1ffaf4809234d26ec8a82b112d79a401a3a3de192eb`. Its final page is the title and note for the steel data collection spreadsheet; the file ends there.
- [`fema403_apd.pdf`](https://www.fema.gov/pdf/library/fema403_apd.pdf): **27 PDF pages**, SHA-256 `e054a70f9410b1fe0b141f0ec2401244183f67da4d0a703df5ffb18483d6f6fc`. PDF page 16 is labeled summary page 2 of 13 and shows rows for A or W14A, B or W14B, C12a and C12b.

Both source PDFs are preserved separately in native research storage. Page counts were checked with PyMuPDF; the 14-page file's final page and the 27-page file's page 16 were rendered and visually inspected. This is a coverage check, not a line-by-line comparison of the first 14 pages or proof that either PDF is the native field workbook. The 14-page file's absence of the spreadsheet rows is an observation about these downloaded bytes, not evidence of why it was published this way.

## Relationship to previous work and open questions

The investigation had already documented a 14-page incomplete mirror and acquired the 27-page edition; see the prior [steel attribution review](https://github.com/AveLyra/911-conspiracy-investigation/blob/905c696056973d9121206ff56e7df5afa13a4e52/investigation/broader-evidence/steel-attribution-roots-2026-10-27/README.md). This note adds an explicitly identified FEMA-hosted 14-page URL, current byte hashes, and a fresh visual check. It does not claim the absent rows were previously unknown or independently corroborated by the two versions.

On page 16 the FEMA spreadsheet describes W14A and W14B as WTC 7 candidates; NIST's [later inventory](https://nvlpubs.nist.gov/nistpubs/Legacy/NCSTAR/ncstar1-3b.pdf#page=96) lists the corresponding identifiers among unidentified sections. These accounts remain preserved as unresolved: neither this PDF coverage difference nor the labels establish the members' actual building, the reason for the difference, or any intent.

TODO: obtain original field photographs and notes, the native spreadsheet and version history, transfer/custody records, and NIST's item-specific attribution rationale. Establish the provenance and publication history of both FEMA files before attributing the coverage difference to any cause. No current custodian or physical specimen was verified.
