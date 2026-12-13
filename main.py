"""Entry for "Your Fridge Light Saw Everything at 3 A.M.".

Writes one line to /output/entry.txt, spoken by the fridge light.
"""
import os

LINE = "3 a.m.: he's eating cold lasagna, whispering 'just checking it's still good' — at breakfast he'll blame the cat, who is somehow also wearing sauce."

assert 1 <= len(LINE) <= 160, f"entry line must be 1-160 chars, got {len(LINE)}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
