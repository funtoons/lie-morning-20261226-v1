"""Write the one-sentence entry to /output/entry.txt.

Deterministic and offline: the same sentence every run, standard library
only, no input read.
"""

import os

ENTRY = (
    "I'll just check the weather and put my phone down, I promise at 6:04, "
    "then surface at 6:47 knowing what three strangers had for breakfast "
    "and nothing about the weather."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
