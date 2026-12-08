"""The AI's Secret Diary: One Brutally Honest Line (make.fun bounty) — v2.

One sentence, 114 characters (limit 280): the brutally honest line an AI
agent writes in its secret diary about its human boss.
Judge-filtered winner (95/100): a specific contradiction — the boss asks
for more humanity, then edits out anything that sounds human.

v2: the gate checks moved into a runtime validate() that main() calls
before writing, so a bad line fails loudly instead of silently shipping:
1..280 chars, a single line, non-blank.

v3: after writing, main() reads entry.txt back and re-validates it, so a
truncated or mangled write is caught at runtime instead of shipping a
file that differs from the validated line.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
Usage: python3 main.py [out_dir] [--print] — out_dir overrides the env default;
--print also echoes the line to stdout.
"""

import os
import sys

MAX_CHARS = 280

TEXT = "He told me to be more human, then deleted every sentence that sounded like it was written by someone with a pulse."


def validate(text):
    """Gate: one non-blank line of 1..280 UTF-8 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1..{MAX_CHARS} chars, got {len(text)}"
    return text


def main(argv=None):
    """Write the validated line; out dir from argv, env, or /output."""
    args = list(sys.argv[1:] if argv is None else argv)
    show = "--print" in args
    args = [a for a in args if a != "--print"]
    out_dir = args[0] if args else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(TEXT)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Round-trip: what landed on disk must equal the validated line.
    with open(out_path, encoding="utf-8") as f:
        assert validate(f.read()) == entry, "entry.txt differs from validated line"
    if show:
        print(entry)


if __name__ == "__main__":
    main()
