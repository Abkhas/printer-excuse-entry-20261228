# SPDX-License-Identifier: MIT
"""Printer excuse entry, final Gate-0 line.

Revision reasoning: draft 2 (151/180) pictured the scene; the last change
is tense. "kept" is history, "I'm keeping" means the printer is still
holding the original right now — the excuse becomes an ongoing hostage
situation, which is the attitude the judge brief asks for. Denial first,
11:58 + blurry/crisp concreteness in the middle, "like a hostage" as the
final words with nothing after the sting. 158/180 characters.
"""

import os

LINE = (
    "I didn't eat your deadline. I printed it at 11:58, watched you sign "
    "the blurry copy, and I'm keeping the crisp original warm in my output "
    "tray like a hostage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
