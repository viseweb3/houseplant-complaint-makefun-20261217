"""A houseplant's one-line complaint, for a make.fun bounty."""
import os

ENTRY = "A week without water. I'm not wilting, I'm documenting — and the cactus saw everything and will testify."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
