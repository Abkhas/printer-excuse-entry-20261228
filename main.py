# SPDX-License-Identifier: MIT
"""Printer excuse entry, revision 2 — duplex.

Why the duplex line replaces the scan-boss champion: one ordinary
double-sided print at 11:58 puts the deadline proposal on the front
and a private March resignation draft on the back, so the printer's
own helpfulness creates the disaster. HR flipping the sheet over is
the concrete turn, and the final two words, "Both accepted.", land
the irreversible consequence with nothing after them to deflate it:
the proposal and the resignation both go through. 144/180 characters.

Revision 3 (P1-lift candidate, not yet seated): the seated duplex
line was adapted by a rival, so this candidate keeps the March
resignation behind the 11:58 proposal but adds the printer's own
timing and malice — it waited until the owner was trapped in the
lift, HR signed both sheets, and the consequence escalates past
acceptance: the owner is promoted out of the building. The final
phrase is the irreversible twist. 172/180 characters.
"""

import os

LINE = (
    "I waited until you were in the lift, then duplexed your March "
    "resignation draft behind the 11:58 proposal. HR flipped it, "
    "signed both, and promoted you out of the building."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
