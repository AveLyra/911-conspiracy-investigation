# FAA R03 transcript cover: newly acquired CD file and distinct labels

**December 12, 2026.** The National Archives' [box 38 finding aid](https://www.archives.gov/research/foia/faa-finding-aid-36-47) lists ZDC-113 as a CD containing a digitized file named `Aal77 R03 CVR LTR.doc` (NAID 7596361). We acquired the [Archives-hosted Word file](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-113-Aal77-R03-CVR-LTR.doc), SHA-256 `ca7bf56c7d0b8000dd4b34518eae75cb3dda269f0a8af53fc90f9d0c61e54709`, 33,792 bytes. It is a digital file, not the physical CD or a verified source recording.

## What was read

`textutil -convert txt -stdout` extracted text whose SHA-256 is `aaa7633c94ab8628d5a7b459b4f25f4eb12d6f973bdac0e360ae47908da8b9ee`. Extraction lines 4–8 and 23–28 display a Washington ARTCC full-transcript cover dated **January 17, 2002**, addressed to accident file ZDC-ARTCC-212, describing the **R03 position for 1226–1246 UTC on September 11, 2001**. Lines 32 and 45 list Moorefield Radar as R03 and identify AAL77 among the transmitting agencies. These are the document's descriptions; they do not independently establish the content, continuity or timebase of its underlying audio.

Extraction line 70 separately contains the internal working-paper label `AAL77 full transcript R05 ace cover.doc`; line 71 ends in `09/19/2001`. Preserve those labels alongside the R03 body and January 17, 2002 cover date. They do not themselves establish that the document transcribes R05, that its body is wrong, when it was drafted, or why the labels differ. The relation to other files and any template reuse remain untested. The extracted words have not been checked against a rendered page.

The filesystem `file` utility reports embedded creation and last-saved timestamps of **June 10, 2005, 21:48** and last-printed time **January 17, 2002, 16:26**. These are metadata as reported by the utility; timezone, copying, conversion and their original meaning are unverified. Keep them separate from the cover's displayed date and the working-paper line. They do not establish document alteration or an accurate creation timeline.

## Comparison and limits

The previously reviewed [September 2001 draft and April 2002 full transcript](https://github.com/AveLyra/911-conspiracy-investigation/blob/8981bf18a05ca7c3efbff30e526f51ff66fe7eb3/investigation/broader-evidence/faa-r03-full-transcript-crosscheck-2026-12-12/README.md) describe coverage ending 1245 and 1246 respectively and preserve the conflicting **1257:59 / 1237:59** response labels and **1237:54 / 1237:55** request labels. This newly acquired cover describes R03 through 1246; it has no exchange rows and does not resolve those labels. The [ZDC-119 audio](https://github.com/AveLyra/911-conspiracy-investigation/blob/88cd124f8d49ee33c64ae9a6340281647ca8219d/investigation/broader-evidence/faa-zdc119-r03-acquisition-2026-12-12/README.md) bears the same cataloged interval, but no source join to this document or independent audio-clock test is established.

## TODO

- [ ] Inspect a rendered copy, obtain relevant version history and compare the separately cataloged ZDC-113 R03 transcript, certification and R05 cover against this file without assuming common origin.
- [ ] Perform the previously identified capable-listener review and independent timebase anchoring of ZDC-119; determine the actual source-recording relationship before adjudicating conflicting second labels.
- [ ] Continue the distinct FAA correction and signed administrative-disposition record trails.

Scope: Archives finding-aid row, the downloaded Word file's extracted text and `file` metadata, compared with the cited prior reports. No physical CD, source cassette, editing history or audio was inspected here. Hashes identify bytes and do not authenticate historical accuracy. The full source and extraction remain in the separate native research directory; unrelated personal contact information in the source is not reproduced here.
