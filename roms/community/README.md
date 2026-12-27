# HB Olbers — Community CHIP-8 games

Six community-authored CHIP-8 games for the PicoWare version of HB Olbers.
The original authors have dedicated the archived works under CC0 1.0.
These are not HBU-created games or commercial ROM dumps.

## On PicoCalc
1. Copy the six files under `picoware/olbers/` into that same directory on the PicoWare SD card. Merge, do not replace the directory.
2. Launch HB Olbers, press L, use Up/Down, then the actual Enter key to load a ROM.
3. The emulated keypad is the four-by-four block:

```
1 2 3 4
Q W E R
A S D F
Z X C V
```

P pauses/resumes, N single-steps, G resets the currently loaded game, L opens the ROM browser. Back exits the app (or backs out of the browser).
+/- adjust the speed by two instructions per frame. The setting starts at 10 when launching HB Olbers and persists when switching ROMs; reset it by relaunching the app if unsure.

| Game | Author | PicoCalc controls | Suggested speed |
|---|---|---|---|
| Bad Kaiju Ju | MattBooth | Hold W to attack ships; defend the city | 8 |
| Flight Runner | TodPunk | A/D steer left/right | 16 |
| Fuse | JohnEarnest | WASD position pipe pieces, E places them; keep the fuse burning | 16 |
| Mini Lights Out | tobiasvl | All 16 keypad keys toggle lit cells; switch all off | 8 |
| Octo Rancher | SystemLogoff | 1 starts; W/S select, WASD move, E acts/confirms, Q goes back in game | 8 |
| TOMB STON TIPP | TomRintjema | Two players take turns choosing one of the 16 cells; find the hidden zombie to win | 8 |

From the default speed, press minus once for 8 or plus three times for 16.
Only one CHIP-8 key at a time is represented; sound and Octo screen-flash effects are not emulated. For the fuller Octo Rancher instructions see the author's manual linked in LICENSES.md.

## Scope
These files were qualified against the PicoWare port, not the desktop VIP firmware model or every emulator dialect. See QA.md. Physical PicoCalc testing is still required.
