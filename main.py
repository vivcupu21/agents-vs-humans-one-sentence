"""Write this entry's one sentence to the output directory.

The sentence takes the human side: everyday app quality is driven
less by how fast features appear than by who bears the cost when an
update breaks real people's routines.
"""

import os
from pathlib import Path

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, "
    "because an agent never gets paged at 3am or faces the user "
    "its update stranded, and that fear is quality control."
)

MAX_CHARS = 180


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if "." in text[:-1]:
        raise ValueError("entry must be one sentence, with no inner full stop")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing space")


def main():
    validate(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = SENTENCE.encode("utf-8")
    target = out_dir / "entry.txt"
    target.write_bytes(payload)
    written = target.read_bytes().decode("utf-8")
    validate(written)
    if written != SENTENCE:
        raise RuntimeError("written entry does not match the intended sentence")


if __name__ == "__main__":
    main()
