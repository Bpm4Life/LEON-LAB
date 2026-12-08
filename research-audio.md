# Five-band sound research

Target: Harman MIB2 High P4708/MU1409 with internal amplifier. The reference sound parameter record (0x003000) is 1330 bytes, and the corresponding sound configuration (0x003B00) is 55 bytes. Both use a two-byte big-endian CRC-16/CCITT-FALSE in the observed samples.

Five tone slots were observed. The original three enabled ranges corresponded to 110 Hz, 1 kHz and 10 kHz. The experimental C2 pair enabled five ranges at 110, 250, 1000, 4000 and 10000 Hz. The raw signed range values are -9 and +9; their physical dB scale is not established.

## Recorded historical results

| Pair | Published frequency vector from offline experiment |
|---|---|
| Stock / stock | 110, 1000, 10000 |
| Candidate sound / stock config | 110, 1000, 10000 |
| Stock sound / candidate config | 110, 20, 1000, 20, 10000 |
| Candidate / candidate | 110, 250, 1000, 4000, 10000 |

The archived ARM test results reported valid envelopes, publication callbacks, both first-notification orders and a runtime reload. The pair differed from the baseline by 13 body bytes in total. Original and experimental input hashes/CRCs were independently checked in the research archive. One partial sound dataset vehicle write and readback was reported, followed by restoration; full pair persistence, physical five-band response and complete vehicle HMI operation are not established.

The public tool is an independent read-only parser; it does not reproduce the proprietary loader or write candidate bytes. Synthetic unit tests validate parser behavior only. No ready-to-flash files are distributed.

Community context: [MQB MIB2 sound datasets](https://github.com/nirvananils/mqb-mib2-sound-datasets).
