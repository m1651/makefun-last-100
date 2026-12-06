"""What You'd Do With Your Last $100.

Writes a single line (at most 280 characters) to /output/entry.txt saying
exactly what the entrant would spend their last $100 on and why.

Python standard library only; no third-party imports.
"""

import os

LINE = (
    "I'd buy my daughter the $100 shoes she's circled for months and walk "
    "home in my old ones, because my last $100 should buy the look on her "
    "face, not another bill paid on time."
)

MAX_CHARS = 280


def validate(line):
    """The gate: UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    for ch in line:
        if ord(ch) < 0x20:
            raise ValueError("entry must not contain control characters")
    if "$100" not in line:
        raise ValueError("entry must name the concrete $100 spend")
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d characters to %s" % (len(line), out_path))


if __name__ == "__main__":
    main()
