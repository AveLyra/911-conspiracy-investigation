# FAA R03 floppy-disk transcript and recording catalog lead

Accessed December 12, 2026. The [National Archives finding aid, box 38](https://www.archives.gov/research/foia/faa-finding-aid-36-47) lists a floppy disk, **ZDC-114**, with an R03 transcript file and independently lists **ZDC-119**, a cassette labeled R03 1226–1246 UTC and an associated MP3 catalog entry. This comparison advances the [previous R03 source check](https://github.com/AveLyra/911-conspiracy-investigation/blob/8981bf18a05ca7c3efbff30e526f51ff66fe7eb3/investigation/broader-evidence/faa-r03-full-transcript-crosscheck-2026-12-12/README.md); it does not replace it.

## Acquired document and comparison

The Archives' [ZDC-114 R03 Word file, NAID 7596374](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/e-Other/1-ZDC-114-AAL77-R03-Trans.doc) was acquired and retained locally. SHA-256: `dae1464bebe696862462642a7c8ac43fb7903e8d61d21c1b98eeb6584f91f0c4`. The finding aid describes its media as a 3.5-inch floppy disk; this downloaded file is a digital copy, not the physical floppy or proof of its chain of custody. The file's text labels itself a full R03 transcript for **1226–1246 UTC**.

Extraction with macOS `textutil -convert txt -stdout` gives the relevant rows at output lines **590, 595 and 600**: the altitude request at **1237:54**, controller response at **1237:59**, and pilot reply at **1238:03**. The extracted text SHA-256 is `a80ac9c73bde0fecd6d8c9ac51317fc76fcccdfdb18b3743b540dc44fcf86133`. The previously inspected April 2002 full-transcript scan prints these same three labels; the September 2001 draft prints **1237:55**, **1257:59**, **1238:03**, while the NTSB report prints **1237:55**, **1237:59**, **1238:03**. The scan, Word file and NTSB report may share underlying material and are not independent audio corroboration. The Word document's creation and revision history and exact relationship to the two other transcript products have not been established.

## Recording lead and limits

The Archives finding aid lists **ZDC-119**, cassette **R03 1226–1246 UTC**, and an MP3 entry **NAID 7595541**; [catalog entry](https://catalog.archives.gov/id/7595541). This is a concrete candidate for testing the exchange. The catalog label alone does not establish that it is the actual source of any particular transcript, its continuity, its synchronized clock or what it contains. The MP3 was not acquired or heard in this step; its catalog entry is not an audio test.

## TODO

- [ ] Obtain the ZDC-119 digital audio through the verified media store, inspect its provenance and listen to the relevant segment; anchor its clock independently before testing the conflicting second labels.
- [ ] Determine the Word file's version/custody relationship to the draft, later FAA transcript and NTSB report. Preserve 1257:59, 1237:59, 1237:54 and 1237:55 separately until supported adjudication is possible.
- [ ] Keep FAA correction and administrative-disposition records in their existing open queue; this transcript does not supply them.

Scope: downloaded and text-extracted the Word file, examined its cover text and the three rows, and read the finding-aid descriptions. No source audio, physical media, native editing history or timing calibration was inspected.
