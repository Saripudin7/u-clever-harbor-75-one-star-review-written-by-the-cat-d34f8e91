"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup to /output/entry.txt.

Gate: the text must be UTF-8, 1 to 130 characters, and not only
whitespace. Roughly 20 words, one line.
"""

import os

REVIEW = (
    "One star. He stole my chair, my keyboard, my lap \u2014 then talked "
    "to a glowing box all day. I knocked his coffee over. Justice."
)


def main() -> None:
    # Validation guard: the sealed gate requires 1-130 characters,
    # UTF-8 text, and not only whitespace. Fail loudly instead of
    # writing an invalid entry.
    if not REVIEW or not REVIEW.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    if len(REVIEW) > 130:
        raise SystemExit(
            "entry is %d characters, over the 130-character gate" % len(REVIEW)
        )
    if "\n" in REVIEW:
        raise SystemExit("entry must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
