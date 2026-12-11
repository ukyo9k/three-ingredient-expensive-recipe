"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Spaghetti, butter, Parmesan: pull 2 min early into hazelnut-brown butter, "
    "splash in starchy water, shower in Parmesan, toss till glossy silk coats "
    "each strand."
)


def main() -> None:
    # Gate guards: one line, 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back verification: bytes on disk decode to exactly ENTRY.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
