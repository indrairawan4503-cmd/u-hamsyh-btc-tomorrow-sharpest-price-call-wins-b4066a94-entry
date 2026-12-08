#!/usr/bin/env python3
"""BTC Tomorrow call (variant A: momentum/breakout).

Writes one deterministic two-sentence call for tomorrow (9 Dec 2026) to
/output/entry.txt. No network, no randomness, no clock reads: the text is
fixed at build time from the live market context of the morning of 8 Dec 2026
(BTC ~$47,500, rebounding from a $40,875 Saturday low, Dec 7 high $48,767).
"""

import os
import shutil

CALL = (
    "Tomorrow BTC breaks above $48,767 and pushes toward $50,000 as "
    "Wednesday's 95%-priced-in 25bp Fed hike sparks buy-the-fact momentum "
    "from squeezed shorts. "
    "The call is dead on a daily close below $45,850."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    # Best-effort mirror next to this script; the grader sandbox mounts the
    # repo read-only, so a failure here must never fail the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except OSError:
        pass


if __name__ == "__main__":
    main()
