"""A houseplant's one-line complaint, for a make.fun bounty.

Voice: brittle dignity turning into quiet menace. The plant is not dying,
it is building a case, and the one witness nobody can cross-examine is the
cactus, which needs no water and remembers everything.
"""
import os

ENTRY = (
    "A week without water. I'm not wilting, I'm documenting — "
    "and the cactus saw everything and will testify."
)


def main() -> None:
    # Bounty gate: one line, at most 160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    # The em dash is the pause before the threat lands; keep it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
