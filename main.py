# SPDX-License-Identifier: MIT
"""Printer excuse entry, champion revision.

Why the scan-boss line beats the hostage draft: it is a concrete
escalation, not a static image. One innocent receipt becomes a desk, a
to-do list, and a private insult — each scan worse than the last — then
the printer/scanner voice proudly reports sending all 39 pages to the
boss, making the deadline explicit and the damage irreversible. The
final sting is two words, "In color.", with nothing after it: the extra
effort is the joke. 157/180 characters.
"""

import os

LINE = (
    "You asked me to scan one receipt before the deadline. I scanned your "
    "desk, your to-do list, and 'boss is a clown.' I sent all 39 pages to "
    "the boss. In color."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
