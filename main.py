from pathlib import Path

excuse = "I forgot about the meeting, so when you waved me in, I waved back and kept walking."
Path("/output/entry.txt").write_text(excuse, encoding="utf-8")
