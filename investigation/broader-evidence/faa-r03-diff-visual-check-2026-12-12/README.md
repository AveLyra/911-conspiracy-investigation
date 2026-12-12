# Visual check of selected R03 transcript differences

**December 12, 2026.** A visual check advances the [ZDC-113/ZDC-114 text-extraction comparison](https://github.com/AveLyra/911-conspiracy-investigation/blob/e8df122a53b43f7c33c6920b43979fb1c2c4eb45/investigation/broader-evidence/faa-zdc113-zdc114-r03-compare-2026-12-12/README.md). Selected differences are visible in locally rendered Word files; this does not establish what the source audio contains or which version is correct.

## What was checked

The [ZDC-113](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-113-AAL77-R03-Trans.doc) and [ZDC-114](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-114-AAL77-R03-Trans.doc) original files have SHA-256 `63914ea3ef5f748f472aa729ae673dafdb0836d3afbebcfc932a77f45f6fb9a0` and `dae1464bebe696862462642a7c8ac43fb7903e8d61d21c1b98eeb6584f91f0c4`. LibreOffice headless converted each into a 20-page PDF. Derived PDF SHA-256 values are `6fe68beea727fcecfdab24e39d3fbf32c5a21af3ef8690d5721357129b2fc5ac` and `3c5020563391a2ec6802f883e9f3cb677606e1f9a0acc362ecec29a0792e2073`, respectively. `pdftoppm -r 100` rendered four selected pages of each; eight page images were visually inspected side by side. Local images are preserved with the native research. LibreOffice is an independent rendering of the Word bytes, not a screenshot of Microsoft Word or physical paper.

| Entry | ZDC-113 rendered page | ZDC-114 rendered page |
|---|---|---|
| 12:29:09 speaker label | page 5: `R03` | page 5: `COA1535` |
| Controller line | page 8: `1232:41` | page 8: `1232:40` |
| AAL77 readback at 12:40:06 | page 14: `twenty twenty seven` | page 14: `twenty five seven` |
| ZID at 12:45:41 | page 19: same line appears twice | page 20: same line appears once |

The two appearances in ZDC-113 are visibly present in this render; they are not solely an artifact of text extraction. This does not determine how many transmissions occurred, whether a copy/editing error occurred, which readback or speaker label is correct, or why the files differ. Rendered pagination is specific to these conversions. The [full text diff and earlier source references](https://github.com/AveLyra/911-conspiracy-investigation/blob/e8df122a53b43f7c33c6920b43979fb1c2c4eb45/investigation/broader-evidence/faa-zdc113-zdc114-r03-compare-2026-12-12/zdc114-to-zdc113.diff) retain additional unreviewed differences. The separately documented **1257:59 / 1237:59** and **1237:54 / 1237:55** comparisons remain unchanged and unresolved.

## TODO and scope

- [ ] Compare the disputed rows with the source audio using a capable listener; establish recording lineage and clock anchors before deciding words or seconds.
- [ ] Inspect original Word editing history, physical media and any certified final transcript, if available; consider alternative renderers when layout affects interpretation.
- [ ] Continue the separate FAA correction, delivery and signed administrative-disposition trail.

Only the eight selected rendered pages were inspected. No recording was heard; no test attributes intent or historical cause. A visible transcription difference is not, by itself, evidence of falsification or conspiracy.
