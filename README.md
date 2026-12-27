![HB Olbers](hb-classic-banner.svg)

# HB Olbers

<!-- hbu-portfolio-badges -->
[![Ci](https://github.com/HoneyBadgerUniverseLLC/HB_Olbers/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/HoneyBadgerUniverseLLC/HB_Olbers/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/HoneyBadgerUniverseLLC/HB_Olbers?include_prereleases)](https://github.com/HoneyBadgerUniverseLLC/HB_Olbers/releases) [![License](https://img.shields.io/github/license/HoneyBadgerUniverseLLC/HB_Olbers)](https://github.com/HoneyBadgerUniverseLLC/HB_Olbers/blob/main/LICENSE)
<!-- /hbu-portfolio-badges -->

[Project Wiki](https://github.com/HoneyBadgerUniverseLLC/HB_Olbers/wiki)

Formerly HB COSMAC (Apple development name HB 1802 Lab). Named for Heinrich Wilhelm Olbers, who discovered Pallas in 1802. Independent educational software; not affiliated with RCA or its successors. Existing CLI and Python package identifiers remain compatible.

An emulator of the RCA COSMAC VIP, with CHIP-8 as its primary application.
It emulates the CDP1802 processor, memory, display and keypad, and executes
a source-built CHIP-8 interpreter as 1802 firmware. A separate native CHIP-8
engine supports additional SUPER-CHIP features.

The VIP model is a functional reconstruction, not a cycle-exact hardware replica
or a byte-for-byte copy of the historical RCA ROM.

## Native macOS edition

[HB Olbers for macOS](apple/macos/README.md) is a development candidate, not an App Store release.

## PicoWare community ROMs

[Six CC0 CHIP-8 games](roms/community/README.md) are provided for the PicoCalc edition. The collection is kept separate from the native VIP program library. See its [license and provenance](roms/community/LICENSES.md).

## Getting started

```sh
python3 -m chip8 library
python3 -m chip8 run examples/bounce.ch8 --platform vip
```

The desktop application (`python3 -m chip8 gui`) defaults to the VIP platform.
The emulator also includes an assembler, debugger, monitor and program library.

[Instructions](docs/instructions.md) | [User manual](docs/user-manual.md) |
[VIP hardware and firmware](docs/vip.md) | [Programming reference](docs/programmer-reference.md)

[Roadmap](docs/ROADMAP.md)

MIT; see [NOTICE](NOTICE) for provenance and licensing.

Maintained by Honey Badger Universe LLC. Existing copyright, license grants and third-party notices remain in effect.
