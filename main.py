"""The toaster defends its volcanic breakfast."""

import os

# Golden was requested; volcanic arrived instead.
CLAIM = "You asked for golden. I heard volcanic."
EVIDENCE = "The bread entered as breakfast and left as evidence,"
VERDICT = "and frankly, it looks strangely confident."
LIMIT = 200


def build_line() -> str:
    beats = [CLAIM, EVIDENCE, VERDICT]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    excuse = build_line()
    check(excuse)
    emit(excuse)
