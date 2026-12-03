# Hack Computer Capstone — Vishal Singh

- **Name:** Vishal Singh
- **Roll number:** 251730286
- **K used:** 86 (last two digits of the roll number)
- **K mod 3:** 2 — assembler warns if a label is defined more than once.
- **Box:** starts at screen row 86; 20 rows tall; width = 16 × ((86 mod 4) + 1) = 48 pixels (3 words). Starting screen address = SCREEN + (86 × 32) = SCREEN + 2752.

## Folder contents
- `CPU.hdl`, `Memory.hdl`, `Computer.hdl`: Hack computer hardware description.
- `assembler.py`: two-pass Hack assembler.
- `Box.asm`: keyboard-controlled box drawing program.
- `Box.hack`: generated machine code from the included assembler.
- `symbols.txt`: labels and predefined/allocated symbol addresses.

## Build / run
```bash
python assembler.py Box.asm -o Box.hack --symbols symbols.txt
```
Open the project in the Nand2Tetris Hardware Simulator / CPU Emulator. Load the HDL chips and run the official tests listed in the assignment. Load `Box.hack` into the CPU Emulator, enable keyboard input, and hold/release a key.

## Official test screenshots
The official `.tst` files and simulator are not included in this package, so screenshots must be captured locally after running:
`CPU.tst`, `Memory.tst`, `ComputerAdd.tst`, `ComputerMax.tst`, and `ComputerRect.tst`.
Add those screenshots and a screenshot of the running box to the report before submission.

## Mistake fixed (report paragraph)
During testing, I checked the screen address calculation carefully. One screen row contains 32 words, so the next row must begin 32 addresses after the previous row, even though the box itself uses only 3 words. I fixed the pointer update to advance by 32 after drawing or clearing the three words. This prevents the box from appearing as a solid horizontal strip and keeps all 20 rows aligned.
