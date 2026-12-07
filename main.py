"""The 2027 Chaos Forecast Open entry.

Writes one original forecast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Pure standard library only; deterministic output.
"""

import os

LINE = "By March 2027, eggs hit $14 a dozen, the factory gate is padlocked, and Dad mutters, 'We had jobs last Christmas.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
