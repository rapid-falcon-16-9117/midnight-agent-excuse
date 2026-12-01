"""Midnight Red Build: Funniest Agent Excuse.

Writes the final one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt,
or /output/entry.txt when the variable is unset.
"""

import os

LINE = "fix: build still red at midnight \u2014 I renamed the flaky test 'definitely_fixed' and it failed 412 times out of spite."


def main() -> None:
    # Self-check: the gate requires 1-180 UTF-8 characters, not only
    # whitespace, and exactly one line. Fail loudly if that ever breaks.
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(
            f"entry must be 1-180 characters, got {len(line)}: {line!r}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
