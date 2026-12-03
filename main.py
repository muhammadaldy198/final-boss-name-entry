"""Name the Final Boss entry: writes one original final-boss name."""

import os

BOSS_NAME = "Butcher of Suns"


def main() -> None:
    # Gate guard: one boss name, one to three words, within 60 characters.
    assert 1 <= len(BOSS_NAME) <= 60
    assert 1 <= len(BOSS_NAME.split()) <= 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
