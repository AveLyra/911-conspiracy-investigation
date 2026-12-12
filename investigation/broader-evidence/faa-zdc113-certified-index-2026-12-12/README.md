# Washington center certified-index file: recording and rerecording categories

**December 12, 2026.** The National Archives [box 38 finding aid](https://www.archives.gov/research/foia/faa-finding-aid-36-47) lists an AA77 certified-index Word file under CD **ZDC-113**, NAID **7596356**. We acquired its [Archives-hosted digital file](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-113-AAL77-cert-index.doc), 25,088 bytes, SHA-256 `24c9857eb60a2eaf322711175d561d3a51623cac1b0fa6e6cdd05dd439946344`. It is a digital copy, not the physical CD or an independent certification of the file's accuracy.

## Source observations

`textutil -convert txt -stdout` produced text SHA-256 `fb8ca10c646beec698dd59aa540d2d648fc4a0c90aa859740234ea588375d12a`. Extraction lines 3–10 identify **ZDC-ARTCC-212**, **AAL77**, `CERTIFIED INDEX` and **December 10, 2001**, followed by a certification statement about copies of records on file. Lines 12–24 list record categories including `Original Voice Recordings`, `Certified Cassette Rerecordings`, FAA forms, personnel logs, NTAP/DART data, SAR tapes, SATORI and weather products. The extracted text has a typed name and title but this pass did not establish a handwritten signature or native signing event. The original document has not been visually rendered here.

The categories supply a specific provenance and retrieval crosswalk: request the individual recording and rerecording inventories, copy-generation and certification records, timebase information, and links to the corresponding transcript versions. Their appearance in an index is not proof that particular recordings survived, were transferred, are complete, or correspond to the separately cataloged ZDC-119 audio.

## Dates and source limits

The index is dated **December 10, 2001**. The separately acquired [R03 cover file](https://github.com/AveLyra/911-conspiracy-investigation/blob/1cf9c80b8def8f60f0d4d81ee0c23f187cd2ae8d/investigation/broader-evidence/faa-zdc113-r03-cover-2026-12-12/README.md) displays **January 17, 2002**. These are descriptions in distinct documents: the index alone does not establish that this later cover or any specific transcript was among the certified copies, nor does the date difference prove an inconsistency or missing material. Preserve the earlier **1257:59 / 1237:59** and **1237:54 / 1237:55** transcript-label differences and the separately compared ZDC-113/ZDC-114 variants without selecting a controlling version.

The system `file` utility reports creation and last-save timestamps **June 10, 2005, 22:00**, and last-printed **November 28, 2001, 12:56**. These are metadata as reported by the utility; the timezone, conversion history and relationship to the index's displayed date are unknown. The metadata does not establish a historical alteration or resolve the transcript lineage.

## TODO

- [ ] Visually inspect the index and obtain the actual item-level manifests and certification/copy records connecting a specific source tape, rerecording and transcript.
- [ ] Have a capable listener review ZDC-119 and determine independent clock anchors before testing individual time labels.
- [ ] Continue the distinct FAA correction, delivery and administrative-disposition trails.

Scope: finding-aid row, one downloaded Word file's text extraction and `file` metadata, and the cited prior cover comparison. No physical recording, CD, signing event or complete file history was inspected. Hashes establish the identity of examined bytes, not historical truth. The original file and extraction remain in native research storage; the public report omits personal contact information.
