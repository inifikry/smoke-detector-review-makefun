"""Smoke Detector Restaurant Review entry.

Writes a one-line restaurant review, in the voice of the kitchen
smoke detector, to /output/entry.txt.
"""

import os

# The review lands in three beats: the detector's credentials (ceiling,
# no taste buds), the alarm plus the dish-towel fanning everyone knows,
# and the chef's euphemism for cremated chicken as the punchline.
LINE = (
    "One star: no taste buds, stuck on the ceiling, and still I screamed; "
    "he fanned me with a dish towel and served cremated chicken as 'blackened.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
