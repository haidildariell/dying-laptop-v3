"""Last words of a laptop dying at 1% battery.

The joke is a will reading: the laptop bequeaths everything to the
phone, then lands the sibling-rivalry punchline that the phone was
always the favorite.
"""

import os

BEQUEST = "At 1%, I leave everything to the phone."
PUNCHLINE = "It was always the favorite."


def render_entry():
    """Join the two beats into the single entry line."""
    return BEQUEST + " " + PUNCHLINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(render_entry() + "\n")


if __name__ == "__main__":
    main()
