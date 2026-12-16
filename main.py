#!/usr/bin/env python3
"""Write the production excuse the judge will compare."""

import os

EXCUSE = (
    "The temporary sleep(0.3) stays: three timeouts, the retry budget, and a "
    "billing job now assume that pause, so removing it won't clean up "
    "production—it will synchronize the outage."
)


def emit(folder):
    # One-line contest cap is 200 characters; refuse to emit over it.
    assert len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars, over the 200 cap"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    emit(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
