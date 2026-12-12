# R03 audio: candidate location for disputed AA77 readback

**December 12, 2026.** A bounded local automatic speech-recognition pass over the already acquired [National Archives ZDC-119 recording](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/b-Voice-Recordings/2-ZDC/c-Moorefield-Sector-R03-Position/1-ZDC-119-AAL77%2C-R03-1226-1246-UTC.mp3) located a **candidate** segment for the AA77 readback that differs in two [released R03 transcript files](https://github.com/AveLyra/911-conspiracy-investigation/blob/e8df122a53b43f7c33c6920b43979fb1c2c4eb45/investigation/broader-evidence/faa-zdc113-zdc114-r03-compare-2026-12-12/README.md). This is a navigation result, not a verified transcription, audio listening or UTC clock measurement.

## Test and result

The source MP3's acquisition SHA-256 is `3932555d9efd635262dd40432fa31bfba62780723db129df3c478e13d9b83abb` ([acquisition record](https://github.com/AveLyra/911-conspiracy-investigation/blob/88cd124f8d49ee33c64ae9a6340281647ca8219d/investigation/broader-evidence/faa-zdc119-r03-acquisition-2026-12-12/README.md)). The previous navigation pass identified a candidate altitude exchange around elapsed seconds 733–780. Based on the later readback's position in the documents, the new pass searched **original-file elapsed seconds 820–1020**; that selection assumes approximate temporal ordering, not a calibrated UTC mapping.

`ffmpeg -v error -ss 820 -i <source> -t 200 -ar 16000 -ac 1 <wav>` produced a WAV with SHA-256 `2e6b2ba7e660d62848f874ba1b659093aef6ccc399f81897807f303a7075b708`. `whisper-cli -ng -m <ggml-base.en.bin> -f <wav> -t 4` used model SHA-256 `a03779c86df3323075f5e796cb2ce5029f00ec8869eee3fdfb897afe36c6d002`. Raw machine output SHA-256 `509817c88022618376a91193615cab7bf990140671608abb01a9a99feb45ab3f`; the raw output and diagnostic log are retained in the native research directory, and the derived WAV in the verified media store.

The machine output at clip-relative **82–86 seconds** suggests an instruction to American 77 to contact Indianapolis Center on `120.27`, followed at **86–93 seconds** by a garbled possible reply. That corresponds to **original-file elapsed seconds 902–913**, not UTC. The automatic reply contains repeated numbers and other implausible words; later segments also show obvious repetition. These errors mean the output cannot choose between the two documents' `twenty twenty seven` and `twenty five seven` readings, identify the speaker reliably, or establish the actual sound. The candidate match is unverified and requires a capable listener.

## Preserved discrepancies and TODOs

ZDC-113 and the AWA-1 scan print `twenty twenty seven`; ZDC-114 prints `twenty five seven` at the documented 12:40:06 row. Both versions remain preserved. Their agreement or disagreement with automatic recognition is not evidence of which is correct, an independently verified frequency, or intentional alteration. The earlier **1257:59 / 1237:59** and **1237:54 / 1237:55** transcript labels remain separate and unresolved.

- [ ] Have a capable listener inspect original-file elapsed seconds 902–913, widen the window as needed, and record audible words, speakers, confidence and alternatives without assuming either transcript.
- [ ] Establish recording source, copy lineage and independently anchored clock before associating an elapsed position with historical UTC seconds.
- [ ] Continue the distinct FAA correction, recipient acknowledgment and administrative-disposition trails.

Scope: one 200-second automatic recognition pass and its diagnostic output. The reviewing model did not perceive or verify the audio; no human listening, voice identification or independent clock calibration occurred. The catalog's time range and media hash do not prove an accurate historical timebase or source-tape completeness.
