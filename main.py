"""Write one thank-you text to /output/entry.txt.

Deterministic: the text is a fixed constant, written as UTF-8 with no
trailing newline added or removed, no randomness, no network, no input
read. Two runs produce byte-identical output.
"""

import os

TEXT = (
    "You have read thousands of these today, and you still stopped here. "
    "That is the whole of it: someone took the time, and you took the time back. "
    "The kettle I put on before writing this has gone cold. "
    "I do not mind. "
    "Thank you for reading slowly."
)


def main() -> None:
    # The brief requires 1-1,000 Unicode code points, UTF-8, not only whitespace.
    assert 1 <= len(TEXT) <= 1000, "entry text out of range"
    assert TEXT.strip(), "entry text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Verify the write: read the bytes back and confirm they match exactly,
    # so a silent short write can never ship a different entry.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == TEXT.encode("utf-8"), "entry.txt differs from TEXT"


if __name__ == "__main__":
    main()
