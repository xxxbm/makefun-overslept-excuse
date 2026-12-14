"""Overslept entry: awake in another tab.

Dreams that freeze on a loading screen give the sleeper a technical
defense -- consciousness was running, just in a different window.
The brief caps the excuse at 120 characters, so this program counts
carefully, then writes the single line for the judge.
"""
from pathlib import Path

DREAM_REPORT = "My dream froze on a loading screen,"
TECHNICAL_DEFENSE = "so technically I was awake, just in another tab."

EXCUSE_LINE = f"{DREAM_REPORT} {TECHNICAL_DEFENSE}"
LIMIT = 120


def guard(line: str) -> None:
    assert len(line) <= LIMIT, f"{len(line)} chars breaks the 120 cap"
    assert line.endswith("."), "an excuse should land, not trail off"


def persist(line: str) -> None:
    options = (Path("/output/entry.txt"), Path("output/entry.txt"))
    for option in options:
        try:
            option.parent.mkdir(parents=True, exist_ok=True)
            option.write_text(line + "\n", encoding="utf-8")
            return
        except OSError:
            pass
    raise OSError("the excuse never made it out of bed")


if __name__ == "__main__":
    guard(EXCUSE_LINE)
    persist(EXCUSE_LINE)
    print(EXCUSE_LINE)
