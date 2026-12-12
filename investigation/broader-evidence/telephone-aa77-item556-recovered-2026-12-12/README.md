# AA11 and AA77: recovered airline response on phone records

**AUD016-A1 / TEL02 / TEL04.** Accessed December 12, 2026. The previously indexed item 556 has now been acquired and read. Its original one-page scan is preserved in the native research directory; the public report does not reproduce contact details or the scan.

## Source and integrity

The source is one member of the [Internet Archive copy of the National Archives 9/11 Commission records released January 14, 2009](https://archive.org/download/911datasets/NARA_9-11_Commission_Records_Released_Jan_14_2009.zip): Team 7, Box 18, `T7 B18 AAL Misc Fdr- 1-20-04 Email from AA re Load Factors- GTE Airphone Call Records- Phone Call from AA 77- Renae May 556.pdf`. An HTTP range from local ZIP header offset **2830955794** was retrieved and the deflate stream extracted. The member name, **46,755-byte** uncompressed length and CRC32 **b32f7553** match the previously preserved central-directory entry; stream end was reached. Extracted PDF SHA-256: `7e02ebe0badb73ee352fdcf9d3cc82c4e5e0c74c5e6b4149089d410e1db6f9e1`. These checks validate consistency with this archive copy, not original-email authenticity or completeness of the larger production. PDF p. 1 was visually inspected.

## What the source says

The January 20, 2004 message describes itself as a **partial response** to Commission requests. Under a heading referring to GTE phones, it says American Airlines did not have telephone-call records from those phones on Flights 11 and 77. It identifies **AT&T Claircom** as the service provider and says Claircom maintained call records, while American received system-wide monthly reliability reports rather than itemized calls for individual flights. It also states that Claircom went out of business in 2002. These are the message author's statements, not an examined carrier contract, data dictionary, successor-custody record or proof that all records were destroyed.

The same page gives passenger and seating numbers and describes a separate reported telephone relay. Those passages have not been joined to underlying manifests, carrier calls or interview originals in this step; the separate claims and existing accounts remain open. The use of a GTE-phone heading and the naming of AT&T Claircom as provider are both preserved as printed descriptions; the page alone does not establish the hardware, network architecture, vendor transition or installed configuration.

## Consequences for the record test

The airline's account offers a concrete lead away from assuming the airline itself necessarily held itemized call data. It is compatible with a later [DOJ transmittal of reproduced carrier records](https://github.com/AveLyra/911-conspiracy-investigation/blob/639bd09f9f8116707df2be5fb04d87472afd58cb/investigation/broader-evidence/telephone-originals-2026-10-27/README.md), but no particular row is joined here. The [GTE patent analysis](https://github.com/AveLyra/911-conspiracy-investigation/blob/e99f7d2dbe070c33cd6320593c74fe725ed98a8c/investigation/broader-evidence/telephone-airfone-patent-billing-analysis-2026-11-26/README.md) concerns a different record context; do not import its field definitions or assume a shared system. The 154/159 duration discrepancy and different zero-duration/connection accounts remain preserved in the [carrier-enclosure review](https://github.com/AveLyra/911-conspiracy-investigation/blob/e99f7d2dbe070c33cd6320593c74fe725ed98a8c/investigation/broader-evidence/telephone-carrier-enclosures-2026-10-27/README.md); this page does not resolve them.

## TODO

- [ ] Obtain the actual carrier agreements, Claircom successor and custody records, native event exports, field dictionary, reliability reports and 2001 system-version records.
- [ ] Obtain the complete dated request, transmission and later supplemental responses; verify the page against an authenticated release.
- [ ] Join native event/leg identifiers to the court exhibit, office/operator records and recipient interviews without assuming caller identity or zero-duration semantics.

Scope: the archive member's single page, local-header/decompression and CRC check; no carrier call record, native message metadata, underlying interview, successor archive or attachments were examined.
