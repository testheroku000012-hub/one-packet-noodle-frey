"""One Packet, One Genius Upgrade -- Frey's entry.

Writes a single vivid sentence naming the one upgrade: a thirty-second
toss through a smoking-hot oiled wok, so wok hei smoke lifts a packet of
instant noodles into a hawker-stall bowl.

Standard library only; no network, no randomness, no clock.
"""

import os
from pathlib import Path

LINE = (
    "Toss the drained noodles through a smoking-hot oiled wok for thirty "
    "seconds until the edges char \u2014 wok hei smoke turns the packet "
    "into a hawker-stall bowl at midnight."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(OUTPUT.parent, exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
