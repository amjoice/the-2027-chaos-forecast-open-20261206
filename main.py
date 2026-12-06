#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one line, at most 140 characters,
forecasting how chaotic the 2027 economic crisis will be.

The program writes that one line to entry.txt inside the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). It uses only the
Python standard library, touches no network, and is deterministic:
every run produces byte-identical output.
"""

import os

LINE = (
    "In 2027 the bus-stop fare board will need a clock: "
    "'3 coins at 08:00' — by 17:00 it's 8, and the driver "
    "warns, 'Blink and it's 9.'"
)


def main():
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
