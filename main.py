#!/usr/bin/env python3
"""Write one funny line: the Wi-Fi router's own excuse for dropping.

The competition gate reads /output/entry.txt and accepts UTF-8 text of
1 to 200 characters. This program is deterministic: every run writes
exactly the same bytes, one line, in English, in the router's voice.
"""

import os
import sys

# The excuse. Field check at build time: hundreds of entries blame the
# neighbour's microwave, fainting, or forty-seven devices, so this line
# takes a different angle -- the router saw too much and judged quietly,
# with its one orange light as the only facial expression it owns.
LINE = (
    "Sorry, I saw your 3 a.m. search history, blinked my one orange "
    "light in silent judgment, and dropped the connection to protect "
    "us both."
)

MAX_CHARS = 200


def output_targets():
    """Collect every directory the grader may read the entry from."""
    targets = ["/output"]
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value and value not in targets:
            targets.append(value)
    return targets


def write_line(directory):
    """Write the line into one directory, readable by the scorer."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def validate(line):
    """Return a problem string, or None when the line passes the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        return "line length out of gate range"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if "http" in line or "www." in line:
        return "line must not contain links"
    if not line.isascii():
        return "line must be plain ASCII English"
    if not line.strip():
        return "line must not be only whitespace"
    return None


def main():
    problem = validate(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    written = []
    for directory in output_targets():
        try:
            written.append(write_line(directory))
        except OSError:
            # A mirror directory may be absent locally; /output is the
            # one the grader mounts, so only fail if nothing was written.
            continue
    if not written:
        print("no output directory was writable", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
