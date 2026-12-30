"""Stopping Would Only Encourage Her.

A one-sentence excuse in the bus's own voice for driving right past
a waiting rider's stop, written to /output/entry.txt.
"""

import os

ENTRY = (
    "I saw you waving, but the woman in seat four had just pulled "
    "the cord for the third time to check it still worked, and "
    "stopping would only encourage her."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
