"""He Waved. You Hid. — one text reply from a dad to his kid."""
import os
ENTRY = ("No. And tell your brother no. The doorbell saw you both "
         "at 3:47. He waved. You hid. Twice.")
def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.startswith("No. And tell your brother no.")
    assert ENTRY.endswith("Twice.")
    assert len(ENTRY) == 90  # gate limit is 160; every word earns its place
    assert ENTRY.count(".") == 6  # refusal, refusal, receipt, wave, hide, button
    assert "brother" in ENTRY and "doorbell" in ENTRY
    assert ENTRY.isascii() and "\n" not in ENTRY  # one plain text, no wrapping
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
if __name__ == "__main__":
    main()
