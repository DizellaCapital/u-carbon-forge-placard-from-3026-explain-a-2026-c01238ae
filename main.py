"""Placard from 3026 — microwave oven wall card.

Writes one deadpan museum label sentence to /output/entry.txt.
Stdlib only, deterministic, no network, no randomness.
"""

import os

TEXT = (
    "A metal box that heated food by agitating the water in the food, "
    "whose owners typed in a time and then opened the door at 0:01 "
    "rather than wait for the beep."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
