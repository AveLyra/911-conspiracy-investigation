# National Archives ZDC-119 R03 recording acquired

December 12, 2026 · FAA operational record. This is an acquisition and integrity result, not a listening or timing test. It advances the [ZDC-114 transcript and ZDC-119 catalog lead](https://github.com/AveLyra/911-conspiracy-investigation/blob/fb8557a029dc8c97ba0def0ebd94391696999e84/investigation/broader-evidence/faa-zdc114-r03-native-transcript-2026-12-12/README.md). The previous records and their conflicting labels remain unchanged.

## Source and acquisition

The [National Archives box 38 finding aid](https://www.archives.gov/research/foia/faa-finding-aid-36-47) lists **ZDC-119**, cassette **R03 1226–1246 UTC**, and an MP3 catalog entry **7595541**. The [public MP3](https://catalog.archives.gov/medialz/dc-metro/rg-237/7419198-9-11-faa/1-AAL-77/b-Voice-Recordings/2-ZDC/c-Moorefield-Sector-R03-Position/1-ZDC-119-AAL77%2C-R03-1226-1246-UTC.mp3) was downloaded to the verified operational media store. The archive HTTP response identified `audio/mpeg`, length **40,689,757 bytes**, and `x-amz-meta-sha256` **3932555d9efd635262dd40432fa31bfba62780723db129df3c478e13d9b83abb**. The downloaded bytes have the same SHA-256, measured with `shasum -a 256`. This confirms agreement with the server-supplied digest at acquisition, not the authenticity or completeness of the original cassette or clock.

`ffprobe` identified MP3 audio, 44,100 Hz, two channels, duration **1271.488063 seconds**, and size **40,689,757 bytes**. The 1226–1246 UTC description is a catalog label; file duration and that label do not independently establish start time, contiguous coverage or synchronization. No source audio was heard in this step. No claim is made that this particular digital object generated the draft, FAA full transcript or NTSB report.

## Conflicting records remain open

The earlier review preserves the September 2001 draft's **1237:55 / 1257:59 / 1238:03** labels, the later FAA full transcript and Word file's **1237:54 / 1237:59 / 1238:03**, and the NTSB report's **1237:55 / 1237:59 / 1238:03**. This acquisition does not adjudicate them or establish that the apparently out-of-sequence label reflects an intentional change.

## TODO

- [ ] Listen to the relevant exchange and retain a reproducible elapsed-time locator and transcription with uncertainty.
- [ ] Identify independent time anchors, source-recorder timebase, chain of custody and digitization records before testing absolute second labels or continuity.
- [ ] Determine the digital recording's relationship, if any, to each transcript and retain all conflicting versions. FAA correction and administrative disposition remain separate outstanding tasks.

Scope: finding-aid entry, public HTTP metadata, byte hash and `ffprobe` metadata. The original physical cassette, its chain of custody, and audio content were not examined.
