"""Cat's Out-of-Office: writes the cat's auto-reply to /output/entry.txt."""

import os

LINE = (
    "Auto-reply: my human is on vacation until Monday, so I'm in charge. "
    "Your email was reviewed from atop the fridge and knocked onto the floor for later."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
