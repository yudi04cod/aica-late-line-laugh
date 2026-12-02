#!/usr/bin/env python3
"""Late Line, Big Laugh -- make.fun entry.

Writes one short line, the funniest excuse for being late to work,
to /output/entry.txt. Deterministic: no randomness, no network, no
input beyond this file, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "I got stuck behind a funeral procession and overtaking felt like "
    "the kind of thing HR would hear about."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
