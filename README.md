# LEON LAB — MIB2 Infotainment Research Toolkit

Independent, offline-first research into legacy automotive infotainment interoperability, repairability and reproducible testing. Reference platform: 2015 SEAT Leon 5F, Harman MIB2 High, MHI2_ER_SEG11_P4708 / MU1409 (H40).

**Research software only.** No vehicle writes, firmware patches, credential bypasses or OEM binaries are distributed. The tools analyze local files and synthetic test cases. A valid checksum is not a safety guarantee.

## Research areas

| Area | Status | Details |
|---|---|---|
| Audio: five-band EQ | Five bands working on reference vehicle (operator-reported) | [Audio](research-audio.md) |
| Dataset integrity and recovery | CRC/fallback research; B200500 resolved on reference vehicle (operator-reported) | [Reliability](research-reliability.md) |
| CarPlay to analog instrument cluster | Host proof of concept; target integration pending | [Navigation](research-navigation.md) |
| ARM / QNX emulation | Research evidence, partial target boot | [Emulation](research-emulation.md) |
| Climatronic and BAP | Capability-gating investigation | [Climate](research-climate.md) |

## Latest field milestone — 2026-12-09

The reference vehicle's five-band EQ is operating, with a reported improvement in vocal and instrument separation. The operator subsequently reported that the recurring B200500 dataset faults were resolved, all infotainment functions tested remained working, and the sensor test showed zero. This is a field observation, not an independent acoustic measurement or a universal compatibility guarantee. See [Audio](research-audio.md) and [Reliability](research-reliability.md) for evidence boundaries.

## Run locally

Python 3.10+; no third-party dependencies. From the repository root:

```sh
python -m unittest -v
python leonlab_cli.py --help
python leonlab_cli.py inspect local.bin --kind sound
python leonlab_cli.py compare before.bin after.bin
python leonlab_cli.py eq local-sound.bin local-config.bin
```

Files stay on your computer. Input must be raw binary; use --hex for plain hexadecimal text. Commands never modify files. The EQ command reports observed slot fields and raw range values, not acoustic calibration. Unknown formats should not be interpreted as compatible.

See [evidence policy](research-evidence.md) and [contribution guidelines](CONTRIBUTING.md). Historical experiments are explicitly separate from tests executable in this repository.

## License and attribution

Original project code and author-written documentation are offered under MIT. No manufacturer code or datasets are included or relicensed. Manufacturer and product names identify research targets; this project is unaffiliated with them. Community projects are credited in the relevant research notes.
