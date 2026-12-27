# SPDX-License-Identifier: MIT
"""Printer excuse entry, revision 2 — duplex.

Why the duplex line replaces the scan-boss champion: one ordinary
double-sided print at 11:58 puts the deadline proposal on the front
and a private March resignation draft on the back, so the printer's
own helpfulness creates the disaster. HR flipping the sheet over is
the concrete turn, and the final two words, "Both accepted.", land
the irreversible consequence with nothing after them to deflate it:
the proposal and the resignation both go through. 144/180 characters.
"""

import os

LINE = (
    "I printed your deadline at 11:58, double-sided. Front: the proposal. "
    "Back: your resignation draft from March. HR flipped it over. "
    "Both accepted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
