# Entry: Mount Fuji — one emoji for a dream vacation.
# The generic picks are the beach, the palm tree, the plane, the island.
# Mount Fuji names one particular dream: Japan, the mountain, the postcard
# itself. A stranger sees the place before reading a word, and it is specific
# rather than any holiday — a trip with a destination, not a screensaver.
import os
import shutil

ENTRY = "\U0001f5fb"

OUT = os.environ.get("MAKEFUN_OUT", "/output")

os.makedirs(OUT, exist_ok=True)

for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

assert ENTRY.strip() != "", "entry must not be only whitespace"
assert len(ENTRY) == 1, "entry must be exactly one emoji"
assert 1 <= len(ENTRY) <= 8, "entry must be 1 to 8 characters"

with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
