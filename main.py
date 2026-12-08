# make.fun entry: Funniest CAPTCHA One-Liner
# Writes the single best-scoring line (see CANDIDATES.md) to /output/entry.txt.
# Python 3 stdlib only, no network, deterministic.

import os

# Why this line won (see CANDIDATES.md for the full 8-line scored table):
# the CAPTCHA catches the human in a specific, instantly visual mistake
# (fire hydrant instead of traffic lights), then turns the failure itself
# into the proof of humanity. Polite, suspicious, faintly smug: the machine
# keeps the upper hand while letting the human pass. 140 characters.
LINE = (
    "I asked for the traffic lights and you clicked a fire hydrant. "
    "Honestly? That kind of mistake is the best proof you have given me all day."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
