# R03 audio: candidate location for repeated transcript entry

**December 12, 2026.** A local automatic speech-recognition pass searched the end of the already acquired [National Archives ZDC-119 recording](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/b-Voice-Recordings/2-ZDC/c-Moorefield-Sector-R03-Position/1-ZDC-119-AAL77%2C-R03-1226-1246-UTC.mp3) for a candidate matching the **12:45:41** ZID line. The [prior visual comparison](https://github.com/AveLyra/911-conspiracy-investigation/blob/b29a17bb4b228a7cf385d40e890420a952754da7/investigation/broader-evidence/faa-r03-diff-visual-check-2026-12-12/README.md) found that line twice in a ZDC-113 render and once in ZDC-114; the [AWA-1 scan](https://github.com/AveLyra/911-conspiracy-investigation/blob/8f4e045379500fba298a5cfe301477f08d6aef8e/investigation/broader-evidence/faa-r03-awa1-selected-join-2026-12-12/README.md) also shows it twice. This pass does **not** establish how many transmissions occurred or which representation is accurate.

## Reproducible navigation

The source MP3 acquisition SHA-256 is `3932555d9efd635262dd40432fa31bfba62780723db129df3c478e13d9b83abb`; [source record](https://github.com/AveLyra/911-conspiracy-investigation/blob/88cd124f8d49ee33c64ae9a6340281647ca8219d/investigation/broader-evidence/faa-zdc119-r03-acquisition-2026-12-12/README.md). `ffmpeg -v error -ss 1160 -i <source> -ar 16000 -ac 1 <wav>` produced the final **111.484063 seconds** of the file, WAV SHA-256 `3afd98911584317af755aee7058802090b158b3b066d1ce560af97828dd17fa3`. `whisper-cli -ng -m <ggml-base.en.bin> -f <wav> -t 4` used model SHA-256 `a03779c86df3323075f5e796cb2ce5029f00ec8869eee3fdfb897afe36c6d002`; raw output SHA-256 `9a7255b08816bbadc73086502134b302e43faa25e52c2066a1f741aaa6b504a8`.

At clip-relative **83.36–91.50 seconds**, automatic output suggests a passage resembling the ZID line, followed by a response and other speech. That corresponds to **original-file elapsed 1243.36–1251.50 seconds**, not UTC; the segment boundaries are machine estimates. The output contains misrecognitions elsewhere and cannot reliably count repetitions, prove a match, attribute speakers, or distinguish silence from missed speech. Its output happens to contain one candidate phrase, but that is **not** evidence that the source recording contains only one transmission. No audio was heard in this pass.

A re-encoded listener MP3 for original-file elapsed **1238–1258 seconds** was produced with `ffmpeg -ss 1238 -i <source> -t 20 -c:a libmp3lame -q:a 2 <output>`, SHA-256 `0021cf0c23a7d34061b9a28c203baee7cff12dceb37451488ff2602bcb04f4be`. It and the WAV remain in the verified media store; raw machine output and logs remain in the native research directory. The source was not altered. The excerpt is a derivative, not a replacement for original media.

## TODO and limitations

- [ ] A capable listener should inspect the original and the excerpt, widen the window, identify the relevant speech and count independently audible transmissions while retaining uncertainty.
- [ ] Establish the relationship between the recording and each transcript, its continuity, and independent time anchors before making historical timing claims.
- [ ] Continue the separate FAA correction, delivery and administrative-disposition investigations.

The two-versus-one printed representations and earlier conflicting timing labels remain preserved; no explanation, intent or historical cause is selected. Scope: one machine navigation pass, metadata and derivative preparation only; no human or model listening, independent timing or transcript-source authentication occurred.
