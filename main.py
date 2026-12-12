"""Wi-Fi excuse entry: the router resigns with dignity.

Numbers up front (38 phones, 2 TVs, 1:58 a.m.), a street-level
warung fridge as the load nobody asked about, and the twist in
the last three words: the router did not fail, it chose peace —
an excuse with a resignation letter hidden inside it.

Writes one line (139 characters, under the 200 limit) to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output). Stdlib only.
"""

import os

LINE = (
    "38 phones, 2 TVs, one warung fridge at 1:58 a.m. — I carried "
    "them all through concrete. Then your ranked match asked for "
    "4K. I chose peace."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
