"""Quick Fix, Three Days Later — make.fun one-line entry.

Variants considered:
1. Quick fix complete: renamed the bug to a feature and rewrote the
   module around it.
2. Update: the tiny fix is done, pending only the three services it
   now owns.

Picked the submitted line: cheerful agent voice, concrete gap between
one line and 3 days / 14 files, ends on the renaming image instead of
explaining the joke (award-lessons rule: end on image/action).
"""

import os

ENTRY = (
    "Status: quick fix shipped. The one-line patch needed 3 days, "
    "14 files, and renaming 'temporary' to 'architecture.'"
)
MAX_CHARS = 280


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in text, "entry must be plain UTF-8 text"
    # Revised after running: pin the joke's two numbers so a later
    # wording tweak cannot silently drop the promised-vs-shipped gap.
    assert "3 days" in text and "14 files" in text


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    return out_path


def main():
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
