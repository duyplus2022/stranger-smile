"""Make.fun entry: One sentence that makes a stranger smile.

Writes a single warm, deadpan sentence to <output dir>/entry.txt,
where the output dir comes from MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

SENTENCE = (
    "At least one toddler you waved back to from a bus window still assumes "
    "you are the mayor of that street and sincerely hopes your re-election "
    "is going well."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)

    char_count = len(SENTENCE)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(
            f"Sentence is {char_count} characters; must be within "
            f"{MIN_CHARS}..{MAX_CHARS}."
        )

    # Read the file back and confirm what landed on disk is exactly the
    # sentence we intended to write — no truncation, no added newline.
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != SENTENCE:
        raise AssertionError(
            "entry.txt content does not match the sentence exactly: "
            f"wrote {len(written)} characters, expected {char_count}."
        )


if __name__ == "__main__":
    main()
