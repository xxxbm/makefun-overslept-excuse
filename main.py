"""Funniest excuse for oversleeping (<=120 chars)."""
from pathlib import Path

LINE = "My dream froze on a loading screen, so technically I was awake in another tab."


def main() -> None:
    assert len(LINE) <= 120, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
