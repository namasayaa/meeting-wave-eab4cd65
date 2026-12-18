from pathlib import Path

EXCUSE = "I forgot about the meeting, so when you waved me in, I waved back and kept walking."


def write_entry(directory: Path) -> None:
    if not 1 <= len(EXCUSE.split()) <= 20 or len(EXCUSE) > 150:
        raise ValueError("Excuse exceeds the contest limits or is blank")
    if len(EXCUSE.splitlines()) != 1 or not EXCUSE.endswith("."):
        raise ValueError("Expected one line ending in a period")
    (directory / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry(Path("/output"))
