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

Revision 4 (Q13 candidate, not yet seated): a new rival leg made
the lift line look like career sabotage rather than a deadline
excuse, so this candidate is the printer confessing in its own
embodied voice — it chewed one small word, "not", out of "do not
disclose" on the 11:59 contract, and legal read the rest as a
confession. One missing word inverts the document; the final
phrase is the irreversible consequence. 104/180 characters.

Revision 5 (N3 candidate, not yet seated): two rivals reswapped —
one strengthened the duplex-resignation line, one ate page 6 of a
divorce filing — so this candidate keeps the printer's embodied
malice in one clean chain: it ate page 6 of the 11:58 proposal,
duplexed the signed March resignation behind page 5, and HR
flipping the sheet over is the concrete turn. The final two words,
"Both accepted.", land the irreversible consequence: the proposal
and the resignation both go through. 130/180 characters.
"""

import os

LINE = (
    "Nine years in this drawer, Brenda: I ate page 6 of your 11:58 "
    "proposal and duplexed your signed March resignation behind page 5. "
    "HR flipped it. Both accepted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
