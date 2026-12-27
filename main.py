"""Your Fridge's Funniest One-Line Complaint.

Angles drafted:
1. You open me at 2 a.m., stare for a full minute, then close me like I failed an audition — the leftovers are the same, bestie, it's you who's changed.
2. I keep your secrets cold and your cheese alive, yet you only visit me at midnight, whisper 'there's nothing,' and leave me humming alone.
3. Complaint filed: someone keeps putting an empty milk carton back inside me, as if I run a museum of disappointment.

Winner: Angle 3. The empty-carton grievance is universal, and 'museum of disappointment' is the phrase that sticks.
"""

import os
from pathlib import Path

ENTRY = 'Complaint filed: someone keeps putting an empty milk carton back inside me, as if I run a museum of disappointment.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1 to 280 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "museum of disappointment" in ENTRY and "milk carton" in ENTRY, "complaint must keep the carton and the museum"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: an empty milk carton put back inside is not storage,
# it is a museum of disappointment.
