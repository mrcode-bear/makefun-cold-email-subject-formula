"""Cold-email subject-line formula plus one filled example, under 40 words.

Revision: example names a concrete slow day (Tuesdays) and a real pain
(discounting) so the formula reads reusable, not generic.
"""

import os

TEXT = (
    "Formula: [Name], quick idea to [outcome] without [pain]?\n"
    "Example: Maya, quick idea to fill Tuesdays without discounting?"
)

assert len(TEXT.split()) < 40, len(TEXT.split())


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
