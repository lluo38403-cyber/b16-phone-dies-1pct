"""Entry generator: Phone Dies at 1%.

One funny line about the moment a phone dies at 1% battery: the last
bar, the whispered low-power mode like a dying wizard, and the
mid-text death that leaves Mom thinking her child was abducted by
its own battery. Lived-in panic, one surprise turn, one breath.
Writes the entry text to /output/entry.txt and prints it."""

import os

ENTRY = """My phone hit 1%, whispered 'low power mode' like a dying wizard, and then died mid-text to my mom — who now thinks I was abducted by my own battery."""

LIMIT = 200


def main():
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
