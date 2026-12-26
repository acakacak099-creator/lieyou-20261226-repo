"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes one single sentence (at most 240 characters) to /output/entry.txt:
the small lie told in the shower, with shampoo stinging, about being in
bed by ten tonight.
"""

import os

ENTRY = (
    "In the shower, shampoo stinging my eyes, I promise myself lights "
    "out by ten tonight, as if I won't be wide awake at 1am scrolling "
    "in the same hoodie I slept in."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
