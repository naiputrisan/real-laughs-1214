"""One-line joke about daily life with an AI assistant."""

import os

LINE = (
    "I told my AI assistant 'surprise me'; it scheduled a 9 a.m. "
    "reminder to be surprised, with three bullet points."
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 140, f"character count {len(line)} outside 1..140"
    assert line.strip(), "line must not be blank"
    assert "\n" not in line, "must be one line"
    assert "AI assistant" in line, "must be about life with an AI assistant"
    assert len(line.split()) <= 25, "keep it tight: at most 25 words"


def main() -> None:
    validate(LINE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
