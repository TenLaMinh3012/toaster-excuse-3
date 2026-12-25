"""The toaster explains the burnt breakfast."""

import os

TEXT = (
    "You asked for golden. I heard volcanic. The bread entered as "
    "breakfast and left as evidence, and frankly, it looks strangely confident."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
