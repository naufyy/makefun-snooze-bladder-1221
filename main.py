"""A sleepy committee negotiates with the alarm for five more minutes."""

from pathlib import Path

ENTRY = "Five more minutes, please — my brain voted yes, my legs abstained, and only my bladder is campaigning for the other side."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
