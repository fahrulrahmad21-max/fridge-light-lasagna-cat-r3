"""Entry for "Your Fridge Light Saw Everything at 3 A.M.".

The fridge light reports what it saw: a specific leftover eaten at
3 a.m., the excuse mumbled mid-bite, and who gets blamed at
breakfast. The line is assembled from those named parts and written
to /output/entry.txt; the gate accepts 1 to 160 characters.
"""

import os

TIME = "3 a.m."
LEFTOVER = "cold lasagna"
EXCUSE = "just checking it's still good"
BLAMED = "the cat"
TURN = "who is somehow also wearing sauce"

LINE = (
    f"{TIME}: he's eating {LEFTOVER}, whispering '{EXCUSE}' "
    f"— at breakfast he'll blame {BLAMED}, {TURN}."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry line must be 1-160 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
