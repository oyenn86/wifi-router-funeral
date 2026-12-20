"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (1-240 characters) to /output/entry.txt.
The joke: treat a dead router like a deceased loved one and hold a
candlelit funeral for it, because being publicly mourned while still
plugged in is the fastest way to embarrass electronics back to life.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, I hold a candlelit funeral for the router and "
    "let every phone deliver a eulogy, because nothing resurrects "
    "electronics faster than being mourned while still plugged in."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
