"""Write the router's one-line excuse for dropping the connection."""

import os

LINE = (
    "I was holding your Zoom call together with one blinking light "
    "and pure spite — then someone flushed and the smart toilet joined the call."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must fit the 200-character gate"
    assert "\n" not in LINE, "entry must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
