"""One pack of instant noodles reviews the human who keeps boiling it.

The whole entry is a single Yelp-style line spoken from inside the
packet: a star rating up front, the exact small hours of one repeated
night, and a closing verdict that follows from the routine itself.
This program simply writes that line to entry.txt in whichever output
directory the harness points at.
"""

import os
from pathlib import Path

# The review. Two stars, because the service is punctual but the
# establishment (a sink at 2:07 a.m.) leaves something to be desired.
REVIEW = (
    "★★☆☆☆ 2:07 a.m., fourth night running: he sets a 6:30 gym alarm, "
    "googles 'is 4 hours of sleep enough,' then eats me over the sink. "
    "I'm an 89-cent dinner and the only commitment he's kept all week."
)


def output_dir() -> Path:
    """Where the harness wants entry.txt, falling back to ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("output")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
