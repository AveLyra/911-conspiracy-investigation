# Scooby research supplement — 15–16 November 2026

The November 15 transcript supplement and R01 archive are preserved alongside the five November 16 chat reader records. The latter are ChatGPT Work conversations. Findings below are reported by those conversations and have not been independently verified here.

## R08 — Physical Connection Model

[Original conversation](https://chatgpt.com/g/g-p-6aed53a21aec8191b9aab8307b9c8e49-scooby/c/6afb71de-4a2c-83e8-9ba5-9000015c736e) · [Reader record](chat-records/6afb71de-4a2c-83e8-9ba5-9000015c736e.json)

## R08 physical-model validation: stopped at the input gate

I located and verified the complete 15 November ambient benchmark package. Its SHA-256 is `ac62e10a6a0bbf098f42873f10104839cd116b8326338756d139326b1c9c9506`. The package’s internal manifest hashes match the verified NIST ambient workbook (`CB-DA-AMB.xlsx`, SHA-256 `5cd2e238…5c2ff648`) and instrumentation drawings (`drawings.xlsx`, `0a122ced…5b0761c8`). The recovered native-source bundle also contains all six NIST XLSX files and their hashes.

The prior benchmark preserves the first loading limb’s rules: fit on 5–25 kN, hold out 25–45 kN, and assess above 45 kN separately through the 63.262 kN first peak. It records the six deleted intervals as gaps and reports expanded instrument uncertainties of ±8% for actuator load, ±5% displacement, ±9% ambient rotation, and ±5% strain and slip. These limits and observed records are usable; they do not supply the missing physical model inputs.

**I did not build or score a coupled beam–slab–connection model.** The source package does not provide a defensible mapping from the six actuator readings to actual specimen contact forces and locations. The benchmark itself says truss rotation changes load distribution, while the actuator forces only proxy average point load. Without that mapping, the applied load vector is unknown. The available description also lacks enough specimen-specific connection geometry and constitutive information to set bolt/angle behavior, contact, stud load–slip and failure, and fracture parameters independently. Choosing those values would invent inputs and undermine the requested physical validation.

Accordingly, there is no solver run, prediction series, residual/sensitivity analysis, or physical-model baseline to report. The empirical linear model remains a data-based comparator only. The benchmark’s VD1 holdout error of 2.715 mm is its reference result, not evidence of physical-model performance.

The ambient experiment can test structural response at ambient temperature under its documented loading and restraint conditions. It cannot validate high-temperature material degradation, fire boundary conditions, or fire-induced failure—and it cannot establish WTC 7 behavior.

**Smallest decisive missing inputs:** actual specimen contact-force histories and coordinates; detailed CB-DA-AMB connection and fixture geometry; and independently sourced connection, stud, contact, and fracture properties. Until those are available, a coupled physical model would not be independently identifiable or scoreable.

## R21 — Additional Flight 77 Channels

[Original conversation](https://chatgpt.com/g/g-p-6aed53a21aec8191b9aab8307b9c8e49-scooby/c/6afb71ea-2d50-83ea-897e-7298aca8330f) · [Reader record](chat-records/6afb71ea-2d50-83ea-897e-7298aca8330f.json)

## R21 continuation

I reran the available November 13 audit from its verified source archive. The selected baseline reproduces **56/56 engineering matches** and **4/4 frame-counter joins** across four selected frames. It does not verify the reported November 15 result of 16,534/16,534: that decoder, comparator, source archive and row ledger are absent from the supplied project files.

The parameter dictionary contains heading, pitch/roll and acceleration definitions, but the available comparison plan does not establish their CSV columns, valid-value and sentinel rules, or sampling alignment. I therefore did not score those channels or extend into earlier capture segments. The report records the field mappings found, the missing comparison evidence and the boundary of what the reproduced baseline supports.

**Artifacts:**

- :chatgpt-content-reference{index="0"}[Continuation report](sandbox:/workspace/scratch/91b3e21c3d31/R21_Channel_Expansion_Gate_2026-11-16.md)
- :chatgpt-content-reference{index="1"}[Reproduced 56-cell ledger](sandbox:/workspace/scratch/91b3e21c3d31/R21_verified_56_cell_baseline.csv)
- :chatgpt-content-reference{index="2"}[Comparison summary](sandbox:/workspace/scratch/91b3e21c3d31/R21_verified_56_cell_summary.json)
- :chatgpt-content-reference{index="3"}[Final-segment ordering gate](sandbox:/workspace/scratch/91b3e21c3d31/R21_final_segment_ordering_gate.json)
- :chatgpt-content-reference{index="4"}[Artifact checksum manifest](sandbox:/workspace/scratch/91b3e21c3d31/R21_continuation_artifact_manifest.json)

## WTC Visitor Card — Photographic Provenance

[Original conversation](https://chatgpt.com/g/g-p-6aed53a21aec8191b9aab8307b9c8e49-scooby/c/6afb71ee-5320-83e9-be18-f8b030f3fa26) · [Reader record](chat-records/6afb71ee-5320-83e9-be18-f8b030f3fa26.json)

The focused audit is complete. **The available source pack does not establish that the visitor card was photographed.** It contains a transcription-derived FD-192 locator for 76 photographs and negatives attributed to the NJSP Forensic Photography Unit, but no job sheet, image index, captions, negatives, image files, or image-to-receipt crosswalk. I found no card-level link from 1B14/E01889076 to FD-597 item 2.

The report records the prior request and production coverage, the barcode-crosswalk limits, the exact records still needed, and the distinction between a card image, packaging image, and a written mention. Its SHA-256 is `7b584214fff122faa3d1088113595364cc4671a0fb2c7ecfbb4da996940a01d4`.

:chatgpt-content-reference{index="0"}[Read the archive-ready provenance report](sandbox:/workspace/scratch/c69889e5f3d3/Visitor_Card_Photographic_Provenance_Followup_2026-11-16.md)

## R01 — Beneficial Account Attribution

[Original conversation](https://chatgpt.com/g/g-p-6aed53a21aec8191b9aab8307b9c8e49-scooby/c/6afb71f2-c3d0-83ea-a480-38d3a5a95bff) · [Reader record](chat-records/6afb71f2-c3d0-83ea-a480-38d3a5a95bff.json)

The pilot report, CSV/JSON ledger, and exact transaction pages are **absent** from the supplied sources, so I did not reconstruct or authenticate that subset. The continuation package does contain a source-linked report and ledger based on the preserved SEC records; all 10 files in its manifest passed byte-count and SHA-256 checks.

The available records support the printed aggregate arithmetic and a marked canceled 500 row in the 642 C clearing-firm/customer-class block. They do not join that row to the eight October transactions, a clearing member or broker, a customer or beneficial account, the investigated adviser, or a transaction-specific referral and disposition. The displayed costs and timestamps remain unverified. The SEC’s no-evidence summary is relevant agency evidence, but does not supply those missing joins.

The smallest records needed to resolve the boundary are native exchange/OCC execution and cancellation events with stable IDs; matching bluesheet responses and clearing records; broker account and adviser allocation records keyed to those events; and referral and case-closure records keyed to the same identifiers. No attribution or advance-knowledge inference is supported by the current materials.

:chatgpt-content-reference{index="0"}[Download the R01 continuation package](sandbox:/workspace/scratch/526a80f7d2b6/project_sources/33-R01_Trade_to_Investigation_Continuation_2026-11-15.zip) — SHA-256: `aa3ed27c975689ca4260d0e3b1fad2170934456cf5c9a9c3c3fe36f77597fac4`

## R25 — KBR Final Financial Disposition

[Original conversation](https://chatgpt.com/g/g-p-6aed53a21aec8191b9aab8307b9c8e49-scooby/c/6afb71f8-9028-83e9-ae01-f1f5febe3db2) · [Reader record](chat-records/6afb71f8-9028-83e9-ae01-f1f5febe3db2.json)

Pages 81 and 109 are now reliably readable at high resolution. Page 81 shows a **$325 million total** for order 00050007; page 109 shows a **$50 million NTE CLIN and funded amount**. These are order and funding figures, not final-cost or payment schedules.

The final disposition remains unresolved for task orders 1–4. Senate testimony says their indirect costs still awaited DCAA audits in 2006. The supplied project materials contain no R25-specific request, response, appeal, or production trail for final rate agreements, vouchers, remittances, or closeout records. GAO’s questioned costs, sustained costs, fee-base adjustments, calculated fee effects, award fees paid, and temporary withholding remain distinct; **no cash recovery is established**. I did not calculate profit or margin.

The archive contains the concise report, reproducible CSV ledger, high-resolution page renders, and checksums:

- :chatgpt-content-reference{index="0"}[R25 final disposition report](sandbox:/workspace/scratch/eae57de1c9dc/R25_final_disposition/report.md)
- :chatgpt-content-reference{index="1"}[Accounting ledger](sandbox:/workspace/scratch/eae57de1c9dc/R25_final_disposition/ledger.csv)
- :chatgpt-content-reference{index="2"}[Checksummed archive](sandbox:/workspace/scratch/eae57de1c9dc/R25_final_disposition_archive.zip)

Smallest next records path: for each of TOs 0001–0004, obtain the final DCAA audit or signed rate/quick-closeout agreement, approved completion voucher, payment-office/Treasury history and any refund or remittance record, plus the closeout file or release. The report identifies the likely agency and contractor records separately.

## Artifact availability

The November 16 R21, visitor-card and R25 outputs reference files in their source conversations. Their binary or standalone file bytes were not available for this archive. R08 reported no physical model run. R01 references the included November 15 ZIP. The November 15 supplement contains the available six chat texts.

The R01 ZIP is also supplied as base64 text for ordinary Git storage. Decode it using the command in the manifest and verify the original SHA-256.
