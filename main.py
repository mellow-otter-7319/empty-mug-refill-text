# SPDX-License-Identifier: MIT
"""Write the one-line entry for Empty Mug, 3 PM: The Refill Text to /output/entry.txt."""
import os

LINE = "u up? - your mug, empty since standup, holding nothing but a coffee ring and a grudge. It's 3 PM. Refill me before I join the succulent."
LIMIT = 159

def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)

if __name__ == "__main__":
    main()
