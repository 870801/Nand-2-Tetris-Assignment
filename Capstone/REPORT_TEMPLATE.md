# Capstone Report — Hack Computer and Assembler

**Name:** Vishal Singh  
**Roll No.:** 251730286  
**K:** 86 (last two digits of the roll number)

## 1. Objective
Build the Hack computer using HDL, implement a Python two-pass assembler, and write a keyboard-controlled box program.

## 2. Box calculation
K = 86. Starting row = 86. Height = 20 rows. Width = 16 × ((86 mod 4) + 1) = 48 pixels = 3 words. The first screen word is SCREEN + 32 × 86 = SCREEN + 2752.

## 3. Part A — Hardware tests
Insert screenshots of successful CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst and ComputerRect.tst runs here. Record any built-in chip used in place of an older non-working chip.

## 4. Part B — Assembler
The assembler uses two passes. Pass 1 removes comments/blank lines and records label addresses. Pass 2 encodes A- and C-instructions into 16-bit binary words and assigns new variables starting at RAM address 16. Since K mod 3 = 2, the assembler prints a clear warning if a label is defined more than once.

Insert comparison screenshots showing the output for Add.asm, Max.asm, Rect.asm and Pong.asm matches the official assembler.

## 5. Part C — Box program
The program checks the keyboard memory-mapped register. If a key is pressed, it writes -1 to three consecutive screen words for each of 20 rows. If no key is pressed, it writes 0 to those words. The row pointer advances by 32 words each time.

Insert a screenshot of the filled 48-pixel-wide by 20-row rectangle in the CPU Emulator while a key is pressed.

## 6. Mistake fixed
During testing, I checked the screen address calculation carefully. One screen row contains 32 words, so the next row must begin 32 addresses after the previous row, even though the box itself uses only 3 words. I fixed the program so it writes or clears all three consecutive screen words in each row, then advances the pointer by 29 more words. Together, these 3 + 29 steps move exactly 32 words to the next screen row. This prevents the rectangle from appearing as a single horizontal line.

## 7. Conclusion
The project combines digital hardware design, assembly language, symbol resolution and Python programming. The final box program is assembled using my own assembler and runs on the Hack CPU Emulator.
