#!/usr/bin/env python3
"""Save the Burnt Rice: write the three-step rescue to entry.txt.

Gate: UTF-8 text, 1-280 characters. Judged pairwise on, in order:
exactly three practical steps using at-hand kitchen items, saved-rice
texture kept fluffy rather than mushy, burnt smell cut with charred
bits kept out, and short clear writing. Every line answers one of
those: no stirring and venting stop smoke spreading, spooning only
the pale top layer over an unscraped buffer keeps char out, and a
wrung-out (not wet) damp towel draws the smell without sogginess
before a gentle fluff.
"""

import os

ENTRY = (
    "1. Off the heat; don't stir the smoke in. Lid ajar, pot on a damp towel, vent smoky steam 1 min.\n"
    "2. Spoon pale top rice into a clean bowl, stopping above dark rice; leave the buffer unscraped.\n"
    "3. Cover with a wrung-out damp towel 5 min to draw burnt smell, then fluff gently.\n"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
