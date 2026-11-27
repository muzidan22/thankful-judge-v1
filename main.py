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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
