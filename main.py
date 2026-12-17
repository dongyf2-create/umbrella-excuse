"""Entry for The Funniest One-Line Excuse Your Umbrella Gave.

An umbrella, speaking for itself, explains why it was nowhere to
be found when the rain started: it stayed home on purpose, tired
of only being remembered on rainy days, so it took the day off.
"""

import os
import sys

# The umbrella's excuse, one funny line, in its own voice.
EXCUSE = (
    "I didn't vanish — I just stayed home, because you only "
    "remember me when it rains, and honestly, that hurts."
)

DESTINATION = os.path.join("/output", "entry.txt")


def deliver():
    """Write the umbrella's excuse out and show it on stdout."""
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as out:
        out.write(EXCUSE + "\n")
    sys.stdout.write(EXCUSE + "\n")


if __name__ == "__main__":
    deliver()
