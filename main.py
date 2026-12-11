"""Phone Dies at 1% — one-line joke for make.fun.

The brief asks for a one-line joke about a phone dying at 1%.
The entry below treats the low-battery warning as a dying
wizard's last whisper, then cuts the phone off mid-text to the
speaker's mom — and the punchline is her conclusion: her child
must have been abducted by the battery itself. The joke works
because everyone has watched a phone die at the worst possible
moment, and the 1% warning always feels like a lie.

The script only validates the joke and writes it to entry.txt.
It charges nothing and drains no battery — unlike the phone in
the joke, it finishes what it starts.
"""

import os

ENTRY = """My phone hit 1%, whispered 'low power mode' like a dying wizard, and then died mid-text to my mom — who now thinks I was abducted by my own battery."""

LIMIT = 500


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Characters: {len(text)}")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
