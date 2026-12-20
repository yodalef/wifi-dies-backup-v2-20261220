"""Entry for the Wi-Fi outage one-sentence competition.

The line leans on a household ritual: the whole family treats a dead
router like a tiny courtroom drama before anyone touches the plug.
"""

import os
from pathlib import Path

# Gate from the kit: the written text must be 1 to 240 characters.
CHARACTER_LIMIT = 240

OUTAGE_PLAN = (
    "When the Wi-Fi dies, my family holds a solemn candlelit tribunal "
    "around the router, each of us confessing one thing we downloaded, "
    "until Dad unplugs it and we all agree the reboot forgives us."
)


def emit_entry() -> Path:
    """Write the one-sentence plan into the output directory."""
    if not 1 <= len(OUTAGE_PLAN) <= CHARACTER_LIMIT:
        raise ValueError(
            f"entry is {len(OUTAGE_PLAN)} characters, limit is {CHARACTER_LIMIT}"
        )
    destination_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.txt"
    destination.write_text(OUTAGE_PLAN, encoding="utf-8")
    return destination


if __name__ == "__main__":
    written = emit_entry()
    print(f"wrote {len(OUTAGE_PLAN)} characters to {written}")
