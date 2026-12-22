# HB Olbers 0.1.0 — User Guide

A small classic CHIP-8 interpreter that runs locally on PicoWare. The built-in diagnostic draws a green hexadecimal 8. HB Olbers is not a full COSMAC 1802 emulator and does not implement SuperChip extensions or audible sound in this release. Different CHIP-8 dialects use different quirks, so not every ROM will behave identically.

## Installation

For local PicoWare testing, copy HB_Olbers.py to picoware/apps on the SD card. If upgrading from HB Olbers Micro, back up and remove the old HB_Olbers_Micro.py to prevent a duplicate launcher entry. Keep the existing picoware/olbers ROM directory. Safely eject the card and open Library > Applications > Custom. No firmware change required.

## Quick start

Launch the app to see Demo 8. P pauses/resumes. N pauses and executes one instruction. G resets the current ROM while retaining the current pause/run setting. In pause mode, reset then single-step six times to redraw the 8. L opens the ROM selector, where Demo 8 is always available. Back from the selector returns paused; Back from the emulator exits.

| Key | Action |
|---|---|
| P | Pause/resume |
| N | Single step (pauses first) |
| G | Reset current ROM |
| L | Open local ROM browser |
| + / - | Adjust instruction batch size (2–30 per approximately 17 ms tick; actual rate depends on device) |
| Up / Down, Enter | In ROM browser, select and load |
| Back / Escape | Cancel browser or exit emulator |

The PC display is the program counter in hexadecimal, useful for observing execution. The speed setting is not separately displayed in this build.

## Virtual CHIP-8 keypad

The PicoCalc keyboard follows the common four-by-four mapping:

| PicoCalc | CHIP-8 hexadecimal key |
|---|---|
| 1 2 3 4 | 1 2 3 C |
| Q W E R | 4 5 6 D |
| A S D F | 7 8 9 E |
| Z X C V | A 0 B F |

Note that Q is a CHIP-8 input, not Quit. Use Back / Escape to exit. Key state is sampled in the emulation loop; sustained or simultaneous key behaviors may differ from historical hardware.

## Loading a ROM

1. Shut down or safely remove the PicoCalc SD card according to PicoWare's normal procedure.
2. On a computer, create the picoware/olbers directory if it does not exist.
3. Copy a legally authorized, classic CHIP-8 binary with the .ch8 extension (not a ZIP archive). The supported size is 2–3584 bytes and even length; names under 80 characters. The chooser lists up to 39 external files plus Demo 8.
4. Safely eject the card, reinsert, and open HB Olbers.
5. Press L, select the ROM, press Enter. Execution starts.

No third-party ROMs are included. Reset or reload starts from initial state. This version does not persist emulator snapshots.

## Troubleshooting

If the ROM is absent, confirm the directory, extension and file size. If a ROM displays an unsupported opcode or memory bounds error, it is incompatible with the supported dialect or invalid; reload Demo 8 or use another authorized ROM. If it waits for a key, use the keypad above. Plus/minus may depend on the PicoWare keyboard mapping. No audible buzzer is implemented. The built-in demo is only a display/control check, not a complete ROM or keypad qualification. Free, MIT licensed.
