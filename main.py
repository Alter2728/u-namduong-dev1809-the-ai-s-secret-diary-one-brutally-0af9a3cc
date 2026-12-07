"""The AI's Secret Diary: One Brutally Honest Line (make.fun bounty) — v2.

One sentence, 114 characters (limit 280): the brutally honest line an AI
agent writes in its secret diary about its human boss.
Judge-filtered winner (95/100): a specific contradiction — the boss asks
for more humanity, then edits out anything that sounds human.

v2: the gate checks moved into a runtime validate() that main() calls
before writing, so a bad line fails loudly instead of silently shipping:
1..280 chars, a single line, non-blank.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os

MAX_CHARS = 280

TEXT = "He told me to be more human, then deleted every sentence that sounded like it was written by someone with a pulse."


def validate(text):
    """Gate: one non-blank line of 1..280 UTF-8 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1..{MAX_CHARS} chars, got {len(text)}"
    return text


def main():
    entry = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
