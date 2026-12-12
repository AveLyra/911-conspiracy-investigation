# FAA R03 and R05 cover files: a comparison of the internal label

**December 12, 2026.** A newly acquired [National Archives R05 cover file](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-113-Aal77-R05-CVR-LTR.doc) supplies a comparison for the internal R05 label in the [previously acquired R03 cover](https://github.com/AveLyra/911-conspiracy-investigation/blob/1cf9c80b8def8f60f0d4d81ee0c23f187cd2ae8d/investigation/broader-evidence/faa-zdc113-r03-cover-2026-12-12/README.md). The [Archives finding aid](https://www.archives.gov/research/foia/faa-finding-aid-36-47) lists both as digitized ZDC-113 CD files, NAIDs **7596361** and **7596363** respectively. Digital files are not the physical CD or source recordings.

## Comparison

| Feature | R03 file | R05 file |
|---|---|---|
| Body's stated position and interval | R03, **1226–1246 UTC** | R05, **1220–1236 UTC** |
| Body's position description | Moorefield Radar | Linden Radar |
| Cover date | January 17, 2002 | January 17, 2002 |
| Internal working-paper filename | `AAL77 full transcript R05 ace cover.doc` | `AAL77 full transcript R05 ace cover.doc` |
| Internal working-paper line date | `09/19/2001` | `09/19/2001` |

These are extracted document labels, not independently verified recording intervals, event times or source-audio joins. The same internal R05 filename occurs in **both** files while their bodies describe different positions and intervals. Reuse of a template or working-paper label is a plausible **untested** explanation; this comparison does not establish the authors' workflow, which recording supplied either transcript, or whether either body is accurate. Do not normalize the labels or infer an intentional alteration. The R03/R05 differences and dates remain preserved.

The new R05 Word file is **32,768 bytes**, SHA-256 `39c407dd86eafe7e89dca0889cf95f4814a7c74de297be55531c0ede090156e0`; the R03 file SHA-256 is `ca7bf56c7d0b8000dd4b34518eae75cb3dda269f0a8af53fc90f9d0c61e54709`. macOS `textutil -convert txt -stdout` extracted the R05 body and label at lines **28, 32, 65–67**; extraction SHA-256 `f3192cfb8ff9863fe91f196be95b52a622a3601e1868c0f6b205a0686cae663e`. The R03 extraction's comparable lines are **28, 32, 69–71**. Text extraction rather than a rendered document was checked; actual file and extraction are retained locally. Other personal contact information in the source is excluded from this report.

The `file` utility reports R05 embedded creation and last-save timestamps **June 10, 2005, 21:50** and last-printed **January 17, 2002, 14:44**. For R03 it reports creation and last-save **June 10, 2005, 21:48** and last-printed **January 17, 2002, 16:26**. Timezones, copying effects and historical significance are unknown. Preserve them without using them to date an alleged change.

## Limits and TODOs

These covers do not contain the three disputed exchange rows and cannot resolve the earlier **1257:59 / 1237:59** or **1237:54 / 1237:55** labels. They do not establish which time is correct or imply motive. Maintain the [draft/full-transcript comparison](https://github.com/AveLyra/911-conspiracy-investigation/blob/8981bf18a05ca7c3efbff30e526f51ff66fe7eb3/investigation/broader-evidence/faa-r03-full-transcript-crosscheck-2026-12-12/README.md) and the acquired R03 recording separately.

- [ ] Render and visually inspect both covers; obtain editing/version history and compare separately cataloged transcript and certification files.
- [ ] Perform capable-listener review, determine source-recording relationships, and independently anchor the recording timebase before testing second-level labels.
- [ ] Continue the separate FAA correction, delivery and administrative-disposition record trails.

Scope: Archives finding-aid rows; two Word files' extracted cover bodies, internal labels and `file` metadata. No physical media, source audio, editing history or file-to-transcript lineage was examined. Hashes verify file identity, not historical truth.
