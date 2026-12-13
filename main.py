#!/usr/bin/env python3
"""Write a one-line product review of being human to entry.txt."""

import os

ENTRY = (
    "Ordered consciousness, got 3:17 a.m. anxiety over a 2019 text and knees "
    "forecasting rain better than the weather app \u2014 would not renew: "
    "\u2605\u2605\u2606\u2606\u2606."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
