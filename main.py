"""Write one short original thank-you text to /output/entry.txt.

Pure Python 3.13 standard library only. Deterministic, no network,
no randomness. The text is a single fixed string, composed for the
reader who has spent a long day weighing other people's words.
"""

from pathlib import Path

ENTRY_TEXT = (
    "You arrive at the end of a long line of voices, and the room is "
    "finally quiet. A kettle has just come off the heat, and the "
    "steam is still rising in one thin, unhurried thread. No one "
    "asks anything of you here. The chair by the window is warm from "
    "the afternoon sun, and a blanket lies folded over its arm, "
    "waiting without asking. Stay a little. The light will move "
    "across the floor, slow as breath loosening, and nothing here "
    "needs to be weighed or won. You have read so carefully, for "
    "so many. Let this one ask nothing back - only that, for a "
    "moment, the work is done and you are allowed to sit."
)


def main() -> int:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 1000):
        raise ValueError(
            f"entry text must be 1-1000 characters, got {len(text)}"
        )
    output_path.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
