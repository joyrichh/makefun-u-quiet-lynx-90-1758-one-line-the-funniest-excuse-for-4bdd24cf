"""Collective complicity, one coffee stop.

No alarm, no snooze, no traffic: the delay is a bus driver being
polite. The setup is believable enough to say to a manager, and the
punchline is that the whole bus - the teller included - chose the
delay. "Somehow we all said yes" admits guilt while spreading it
across forty strangers, which is exactly how real lateness happens.

Rejected drafts: a staff meeting with myself voting 1-0 to ignore
the alarm (clever, less visual), and a train held by a man
apologizing for being late (funny, but nobody pictures it as fast).
"""

import os
from pathlib import Path

# Sealed gate: entry.txt must be UTF-8 text of 1 to 140 characters.
GATE_MAX_CHARS = 140

# Setup anyone can picture, then the twist: every passenger ordered.
EXCUSE = (
    "Sorry I'm late - my bus driver stopped for coffee, asked if anyone "
    "wanted anything, and somehow we all said yes."
)


def deliver() -> Path:
    """Write the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    payload = EXCUSE + "\n"
    assert "\n" not in EXCUSE, "entry must stay on one line"
    assert EXCUSE == EXCUSE.strip(), "no leading or trailing whitespace"
    assert EXCUSE.isascii(), "plain ASCII, no smart punctuation"
    assert 1 <= len(payload) <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(payload)} chars, gate is {GATE_MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(EXCUSE) + 1} chars incl. newline, gate {GATE_MAX_CHARS})")
