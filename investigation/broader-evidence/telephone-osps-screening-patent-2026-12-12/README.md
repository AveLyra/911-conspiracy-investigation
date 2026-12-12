# Operator screening: a “Connect” operation before call answer

**TEL03 / TEL04 · 2026-12-12.** A 1999 Lucent patent application supplies a concrete example in which “Connect” is a network-screening operation preceding routing and answer. It does not establish what the similarly named field in any 2001 call record means.

## Source and observation

[European patent application EP 0 957 623 A2](https://patentimages.storage.googleapis.com/76/82/08/0880e9c773a42f/EP0957623A2.pdf), published November 17, 1999, applicant Lucent Technologies Inc.; acquired December 12, 2026; 11-page PDF SHA-256 `51834ad30070bdc042f3f05c9e38188f68601ba75048b7ddb6c7bd3ac31e2dda`. Its descriptions §§[0012]–[0017], PDF pp. 3–4, describe an operator-assisted screening query and a permitted or denied result. Sections [0026]–[0033], pp. 4–5, describe a reason code, an AMA record, and an SCP “Connect operation” returned to the switching process.

**Figure 3, PDF p. 11, visually checked:** the diagram places the SCP-to-SSP “CONNECT OPERATION” before “ALLOW CALL,” “ROUTE THE CALL,” “ANSWER,” and “TALK.” This sequence is an example in the application. A patent application describes a proposed method; it is not an operating log or proof of deployment in the relevant US network, aircraft system, carrier or software version.

## What it can and cannot test

The diagram is a counterexample to treating the word “Connect” as universally synonymous with an answered conversation. It does **not** show that a particular 2001 record's `Connect` field refers to this operation. It does not prove the converse either: in a different system or field, a connection could denote an answered call. The applicable field dictionary, deployment/configuration, native event records and source-to-exhibit joins remain necessary.

Preserve the existing observations separately: the [carrier-image review](https://github.com/AveLyra/911-conspiracy-investigation/blob/b7acacb001d8faf682e048e667ba1de1148c710e/investigation/broader-evidence/telephone-carrier-enclosures-2026-10-27/README.md) records zero-duration events, selected nonzero intervals, and the early connected/later unconnected descriptions. This patent does not adjudicate those accounts, identify a caller, interpret the SCP values 7565/7555, or establish any particular call's outcome.

## TODO

- [ ] Obtain the actual carrier system and version, field definitions, native event and operator records, clock configuration and source-to-exhibit mapping.
- [ ] Determine whether this screening protocol was installed and whether a named field captures a screening response, a connected leg, billing, answer supervision, or another event. Test alternatives using applicable records, not the shared word alone.

Scope: patent title page, selected paragraphs and visually inspected Figure 3; no carrier source code, configuration, production logs or original calls were examined. `pdftotext` was unavailable; Figure 3 was rendered with `pdftoppm` and visually read. No conflict has been resolved by the patent.
