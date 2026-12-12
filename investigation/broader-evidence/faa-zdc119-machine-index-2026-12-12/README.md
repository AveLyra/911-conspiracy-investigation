# R03 recording: candidate listening window, not a verified transcript

December 12, 2026. [National Archives ZDC-119 R03 audio](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/b-Voice-Recordings/2-ZDC/c-Moorefield-Sector-R03-Position/1-ZDC-119-AAL77%2C-R03-1226-1246-UTC.mp3) · [Acquisition and original SHA-256](https://github.com/AveLyra/911-conspiracy-investigation/blob/88cd124f8d49ee33c64ae9a6340281647ca8219d/investigation/broader-evidence/faa-zdc119-r03-acquisition-2026-12-12/README.md).

## Reproducible navigation test

A local automatic speech-recognition pass suggests that **original-file elapsed seconds 733–780** are a candidate window near the altitude exchange documented in the earlier transcripts. These are **elapsed file positions, not UTC timestamps**. The recognition output contains obvious apparent errors and omits or compresses material; its words, speaker assignments and segment boundaries have not been verified by listening. The tested segment ends at 780 seconds, so it may cut off part of the exchange. This pass cannot establish whether the candidate match is correct, or decide whether the actual event occurred at 12:37:59 or 12:57:59 UTC.

The test extracted original-file seconds 600–780 using `ffmpeg -ss 600 -t 180 -ar 16000 -ac 1` into mono WAV. WAV SHA-256: `34fb023996e75b064361ce742551a814b91bada0f3bd9b99dd12b0b84fab936f`. It ran `whisper-cli -ng -m ggml-base.en.bin -f <wav> -t 4`; model SHA-256: `a03779c86df3323075f5e796cb2ce5029f00ec8869eee3fdfb897afe36c6d002`. The resulting machine navigation text SHA-256: `76bd5d4ca10994b49ee2e74f345ed9634dc45cb25f33f9993001e912bb63a608`. The local report retains the raw machine output and diagnostic log.

The tool returned sound for an excerpt, but the reviewing model could not perceive the audio; no listening occurred. A review copy covering file seconds 720–820 was prepared locally for a listener. A successful extract and machine-generated candidate are not validation of the transcript, identification of its source cassette, uninterrupted recording, or synchronization.

## Conflicts and TODOs

The draft labels the three rows **1237:55 / 1257:59 / 1238:03**; the later FAA full transcript and Word file say **1237:54 / 1237:59 / 1238:03**; the NTSB report says **1237:55 / 1237:59 / 1238:03**. [Source comparison](https://github.com/AveLyra/911-conspiracy-investigation/blob/8981bf18a05ca7c3efbff30e526f51ff66fe7eb3/investigation/broader-evidence/faa-r03-full-transcript-crosscheck-2026-12-12/README.md). Preserve each as printed.

- [ ] A capable listener should check file seconds 720–820, identify or reject the candidate exchange and record exact elapsed positions and confidence; retain the machine output separately.
- [ ] Establish timebase and independently anchored UTC mapping before drawing conclusions about any second-level label; obtain custody, digitization and transcript-source links.
- [ ] FAA correction and administrative disposition remain separate open records.

Scope: one 180-second machine pass, metadata and a review-copy preparation; no verified human or model listening and no absolute clock test.
