# Qualification record — 2026-12-22

Target: HB Olbers PicoWare port, SHA-256 6f0e9273d15757913e827d33850ed9d12a877984b3df72fbc858dded2a8e7954. Mac Studio CPython and PicoWare MicroPython desktop simulator (PicoCalc Pico 2W profile; isolated mock SD, offline, silent).

Each final ROM passed two 3,600-frame CPU runs with cycling and seeded randomized gameplay key input, at the recommended speed. No CPU errors or observed shift/VF ordering differences; multiple framebuffer states in every run. Individual actual app simulator runs asserted the named ROM in RUN mode and injected gameplay keys.

| ROM | CPU frames | CPU cycles (two runs) | Distinct screens (two runs) | Simulator |
|---|---:|---:|---:|---|
| Flight-Runner.ch8 | 7,200 | 57,600 / 57,600 | 1192 / 1207 | PASS |
| Mini-Lights-Out.ch8 | 7,200 | 27,974 / 27,991 | 927 / 881 | PASS |
| Bad-Kaiju-Ju.ch8 | 7,200 | 28,800 / 28,800 | 851 / 851 | PASS |
| Tomb-Ston-Tipp.ch8 | 7,200 | 28,043 / 27,781 | 162 / 220 | PASS |
| Octo-Rancher.ch8 | 7,200 | 28,800 / 28,800 | 105 / 123 | PASS |
| Fuse.ch8 | 7,200 | 55,808 / 55,808 | 450 / 419 | PASS |

Simulator settings: 285 frames (Flight Runner, Bad Kaiju Ju, Fuse), 430 frames (Mini Lights Out, Octo Rancher, TOMB STON TIPP). CPU runs use a nominal 60 Hz software timer; not wall-clock hardware measurements. Tests do not establish complete game playthroughs, audio compatibility, or physical hardware performance. Physical PicoCalc confirmation remains pending.

Main HB Olbers repository: python3 -m unittest discover -s tests -t . — 379 tests, 378 passed, one skipped, zero failures/errors (includes new manifest integrity regression). No emulator implementation changes.

Excluded candidates with incompatible quirks, unsupported performance requirements, or IP uncertainty. Existing SD card data and firmware were not touched.
