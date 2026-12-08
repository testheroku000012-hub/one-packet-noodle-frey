"""One Packet, One Genius Upgrade — entry generator.

Writes one vivid, 167-character sentence to /output/entry.txt.
Standard library only. Deterministic: no network, no randomness,
no clock. The output is a single line with no trailing newline.
"""

import os
from pathlib import Path

SENTENCE = (
    "Toss the drained noodles through a smoking-hot oiled wok for "
    "thirty seconds until the edges char \u2014 wok hei smoke turns "
    "the packet into a hawker-stall bowl at midnight."
)


def validate_sentence(text):
    """Check the entry sentence against the bounty rules.

    Raises ValueError on the first rule violated:
    1-180 characters, exactly one period at the end, single line.
    """
    if not 1 <= len(text) <= 180:
        raise ValueError(
            "sentence must be 1-180 characters, got %d" % len(text)
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("sentence must contain exactly one period, at the end")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line")


def main():
    text = SENTENCE
    validate_sentence(text)

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print("wrote %s (%d chars)" % (out_path, len(text)))


if __name__ == "__main__":
    main()
