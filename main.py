"""The 2027 Chaos Forecast Open entry.

Writes one original forecast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library only; deterministic output.
"""

import os

LINE = "By March 2027, eggs hit $14 a dozen, the factory gate is padlocked, and Dad mutters, 'We had jobs last Christmas.'"

MAX_CHARS = 140


def validate_line(line):
    """The bounty gates the line at 1-140 characters, exactly one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_line(LINE) + "\n")


if __name__ == "__main__":
    main()
