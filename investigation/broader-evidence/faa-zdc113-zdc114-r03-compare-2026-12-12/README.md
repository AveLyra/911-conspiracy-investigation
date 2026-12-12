# Two National Archives R03 transcript files differ in their extracted text

**December 12, 2026.** A newly acquired [ZDC-113 R03 Word transcript](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-113-AAL77-R03-Trans.doc) was compared with the previously acquired [ZDC-114 R03 Word transcript](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-114-AAL77-R03-Trans.doc). The [Archives finding aid](https://www.archives.gov/research/foia/faa-finding-aid-36-47) lists ZDC-113 under a CD, NAID **7596362**, and ZDC-114 under a floppy disk, NAID **7596374**. The files are digital copies, not independently authenticated physical media or independent recordings.

## Reproducible comparison

ZDC-113 SHA-256 `63914ea3ef5f748f472aa729ae673dafdb0836d3afbebcfc932a77f45f6fb9a0`; ZDC-114 SHA-256 `dae1464bebe696862462642a7c8ac43fb7903e8d61d21c1b98eeb6584f91f0c4`. `textutil -convert txt -stdout` produced ZDC-113 text SHA-256 `c93d9990e11c1bf7242a10a04ac388cd321e09f7fb5042a0c3c782a2115be9e8` and prior ZDC-114 text SHA-256 `a80ac9c73bde0fecd6d8c9ac51317fc76fcccdfdb18b3743b540dc44fcf86133`. `diff -u`, with ZDC-114 first, produced the complete [text diff](zdc114-to-zdc113.diff), SHA-256 `c2387efbf7d06f2ce25fe76e0ec97538c8325b89cbaa0d422bf661948fb9ffd8`. Pagination and line wrapping account for some differences; the examples below are substantive extracted-text differences. Neither Word file has been visually rendered in this comparison.

| Location | ZDC-114 extracted text | ZDC-113 extracted text |
|---|---|---|
| **12:29:09** speaker label | `COA1535` (line 226) | `R03` (line 225) |
| Same controller line | `1232:40` (line 386) | `1232:41` (line 386) |
| **12:40:06**, AAL77 | `twenty five seven american seventy seven thanks sir good day` (lines 683–684) | `twenty twenty seven american seventy seven thanks sir good day` (lines 677–678) |
| **12:45:41**, ZID | One matching extracted line (line 982) | Two identical extracted lines (lines 967 and 970) |

These are **conflicting transcript or extraction observations**, not a determination of the actual speaker, words, number of transmissions or event times. The duplicate may involve text structure or transcription, but its cause is untested. At the earlier altitude exchange, both files label the request, controller response and reply **1237:54 / 1237:59 / 1238:03**; they are not independent audio corroboration. The [September 2001 draft and NTSB account](https://github.com/AveLyra/911-conspiracy-investigation/blob/8981bf18a05ca7c3efbff30e526f51ff66fe7eb3/investigation/broader-evidence/faa-r03-full-transcript-crosscheck-2026-12-12/README.md) retain **1237:55 / 1257:59 / 1238:03** and **1237:55 / 1237:59 / 1238:03**, respectively. No value is selected as controlling.

## Tests that could discriminate

- [ ] Render the native Word files and inspect the listed rows, especially the repeated line, to distinguish visible document content from extraction effects.
- [ ] Compare the same rows against source audio with a capable listener, retain the elapsed positions, and establish clock anchors and recording lineage before adjudicating timestamps or words.
- [ ] Obtain revision/certification and media-custody records. Similarity, file metadata and catalog descriptions do not prove a common editing sequence or independent source tapes. FAA correction and administrative-disposition records remain separate TODOs.

Scope: both complete textutil extractions were machine-diffed and the diff read; selected rows above were checked in the extracted texts. Formatting and exact page breaks were not validated, no source audio was heard, and no native revision history or physical media was inspected. Source bytes and full text extractions are retained in native research storage; the published diff contains only the differences between the extracted, publicly released transcript texts. No conclusion about intent or historical cause follows.
