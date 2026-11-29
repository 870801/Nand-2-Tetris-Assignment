#!/usr/bin/env python3
"""Two-pass assembler for the Hack computer (Nand2Tetris)."""
import argparse
import re
import sys
from pathlib import Path

PREDEFINED = {"SP":0, "LCL":1, "ARG":2, "THIS":3, "THAT":4}
PREDEFINED.update({f"R{i}": i for i in range(16)})
PREDEFINED.update({"SCREEN":16384, "KBD":24576})

COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "M":"1110000",
    "!D":"0001101", "!A":"0110001", "!M":"1110001",
    "-D":"0001111", "-A":"0110011", "-M":"1110011",
    "D+1":"0011111", "A+1":"0110111", "M+1":"1110111",
    "D-1":"0001110", "A-1":"0110010", "M-1":"1110010",
    "D+A":"0000010", "D+M":"1000010",
    "D-A":"0010011", "D-M":"1010011",
    "A-D":"0000111", "M-D":"1000111",
    "D&A":"0000000", "D&M":"1000000",
    "D|A":"0010101", "D|M":"1010101",
}
DEST = {"": "000", "M":"001", "D":"010", "MD":"011",
        "A":"100", "AM":"101", "AD":"110", "AMD":"111"}
JUMP = {"": "000", "JGT":"001", "JEQ":"010", "JGE":"011",
        "JLT":"100", "JNE":"101", "JLE":"110", "JMP":"111"}

def clean_source(path):
    cleaned = []
    for original_line, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            cleaned.append((original_line, re.sub(r"\s+", "", line)))
    return cleaned

def assemble(source_path, output_path=None, symbols_path="symbols.txt"):
    lines = clean_source(source_path)
    symbols = dict(PREDEFINED)
    rom = 0

    # Pass 1: collect labels and their ROM addresses.
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", label):
                raise ValueError(f"Line {line_no}: invalid label")
            if label in symbols:
                print(f"Warning: Line {line_no}: label '{label}' is already defined")
            else:
                symbols[label] = rom
        else:
            if line.startswith("(") or line.endswith(")"):
                raise ValueError(f"Line {line_no}: invalid label syntax")
            rom += 1

    # Pass 2: encode A- and C-instructions; allocate variables from RAM[16].
    next_variable = 16
    machine = []
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            continue
        try:
            if line.startswith("@"):
                value = line[1:]
                if value.isdigit():
                    address = int(value)
                else:
                    if not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", value):
                        raise ValueError("invalid A-instruction symbol")
                    if value not in symbols:
                        symbols[value] = next_variable
                        next_variable += 1
                    address = symbols[value]
                if not 0 <= address <= 32767:
                    raise ValueError("A-instruction address must be 0..32767")
                machine.append(f"{address:016b}")
            else:
                if line.count("=") > 1 or line.count(";") > 1:
                    raise ValueError("malformed C-instruction")
                if ";" in line:
                    left, jump = line.split(";", 1)
                else:
                    left, jump = line, ""
                if "=" in left:
                    dest, comp = left.split("=", 1)
                else:
                    dest, comp = "", left
                if dest not in DEST:
                    raise ValueError(f"invalid destination '{dest}'")
                if comp not in COMP:
                    raise ValueError(f"invalid computation '{comp}'")
                if jump not in JUMP:
                    raise ValueError(f"invalid jump '{jump}'")
                machine.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
        except ValueError as exc:
            raise ValueError(f"Line {line_no}: {exc}") from None

    output = Path(output_path) if output_path else Path(source_path).with_suffix(".hack")
    output.write_text("\n".join(machine) + ("\n" if machine else ""), encoding="utf-8")
    # K is taken as the final digit of the supplied roll number: 6, hence K mod 3 = 0.
    # Required feature for this student: save all labels and variables with their addresses.
    Path(symbols_path).write_text(
        "\n".join(f"{name}={address}" for name, address in sorted(symbols.items(), key=lambda x:(x[1],x[0]))) + "\n",
        encoding="utf-8")
    return output, len(machine)

def main():
    parser = argparse.ArgumentParser(description="Assemble Hack .asm into .hack binary.")
    parser.add_argument("input", help="input .asm file")
    parser.add_argument("-o", "--output", help="output .hack file")
    parser.add_argument("--symbols", default="symbols.txt", help="symbol table output (default: symbols.txt)")
    args = parser.parse_args()
    try:
        out, count = assemble(args.input, args.output, args.symbols)
        print(f"Success: wrote {count} instructions to {out}")
        print(f"Symbol table saved to {args.symbols}")
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
