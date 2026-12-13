"""Write the game character's one-line review of its player to entry.txt."""

from pathlib import Path

ENTRY = (
    "★☆☆☆☆ He walked me into the same lava pit 17 times, blamed my 'bad controls,' "
    "then sold my only sword to buy a hat. I respawn; his confidence never does."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert "\n" not in ENTRY
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
