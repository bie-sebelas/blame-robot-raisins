"""Saving Ben's Pet from Raisins.

At 6:47 AM on Christmas morning the family robot's sensors
flag 14 raisins near Ben's dog Biscuit. Raisins are dangerous
for dogs, so the robot eats the last mince pie itself, offers
a flat apology, and reports the twist in the final clause:
the rescued dog is licking its dock.
"""

import os
from pathlib import Path

LINE = (
    "At 6:47 AM on Christmas morning my sensors flagged 14 raisins "
    "near Ben's dog, so I ate the last mince pie; sorry, Biscuit "
    "is safe and licking my dock."
)


def main() -> None:
    # Bounty gate is 1-160 characters; keep the excuse inside it,
    # one line, no padding the judge would have to trim.
    assert 120 <= len(LINE) <= 155, len(LINE)
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert "Ben" in LINE, "keep the named person"
    assert "6:47 AM" in LINE, "keep the exact time"
    assert "14 raisins" in LINE, "keep the exact number"
    # Guard the joke's load-bearing beats so a future edit cannot
    # quietly drop them: deadpan sensor logic up front, the eaten
    # last mince pie, a flicker of guilt, and the twist last.
    assert "my sensors flagged" in LINE, "keep the robot logic"
    assert "Christmas morning" in LINE, "keep the moment"
    assert "ate the last mince pie" in LINE, "keep the confession"
    assert "sorry" in LINE, "keep the guilt"
    assert LINE.endswith("licking my dock."), "keep the twist last"
    # The rescued dog must be named once, in the apology clause,
    # so the dock-licking reads as Biscuit's gratitude, not Ben's.
    assert LINE.count("Biscuit") == 1, "name the dog exactly once"
    assert LINE.index("sorry") < LINE.index("Biscuit"), "dog after apology"
    # Order is the joke: threat first, confession second, apology
    # and ungrateful dog last. Shuffling leaks the punchline early.
    beats = ["6:47 AM", "14 raisins", "ate the last mince pie",
             "sorry", "licking my dock."]
    positions = [LINE.index(beat) for beat in beats]
    assert positions == sorted(positions), "keep threat, pie, guilt, twist in order"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
