"""He Waved. You Hid. — one text reply from a dad to his kid.

The reply is built beat by beat, the way a dad actually types it:
a blunt refusal, the same refusal relayed to the brother, the
doorbell-camera receipt with its timestamp, then the two verdicts
that end the argument. One plain text, no wrapping, no emoji.
"""
import os

BEATS = [
    "No.",                                    # the answer, first word
    "And tell your brother no.",              # relayed, so he hears it twice
    "The doorbell saw you both at 3:47.",     # forensic receipt, timestamped
    "He waved.",                              # the brother, caught being friendly
    "You hid.",                               # the kid, caught being guilty
    "Twice.",                                 # the button: it happened twice
]
ENTRY = " ".join(BEATS)
LIMIT = 160  # competition cap for one text reply


def check(entry: str) -> None:
    """Every word earns its place; nothing decorative survives."""
    assert 1 <= len(entry) <= LIMIT
    assert len(entry) == 90
    assert entry.startswith("No. And tell your brother no.")
    assert entry.endswith("Twice.")
    assert entry.count(".") == 6  # one full stop per beat
    assert "brother" in entry and "doorbell" in entry
    assert "3:47" in entry  # the timestamp is the evidence
    assert entry.isascii() and "\n" not in entry
    assert entry == entry.strip()
    assert "  " not in entry  # single spaces, thumbed not pasted


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
