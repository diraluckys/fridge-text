import os

TEXT = "You opened me four times tonight and chose nothing. I feel so seen, and yet so completely uneaten."
assert 1 <= len(TEXT) <= 160 and "\n" not in TEXT
# Gate: dry, needy, observant about the 3 a.m. open-and-stare ritual.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
