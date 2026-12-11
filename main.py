#!/usr/bin/env python3
"""Funniest Error Message for Real Life - kitfix restructure.

The error line is assembled from a code, a count, and a resignation
note, then checked against the 180-char gate before writing.
"""

import os
import sys


def build_error_line():
    code = "Error " + "ERR_SOCK_404: "
    count = "laundry finished with " + "13 of 14 socks; "
    resignation = "the missing one has resigned " + "from the pair, effective immediately."
    return code + count + resignation


def guard_length(message):
    stripped = message.strip()
    if stripped != message or not stripped:
        raise ValueError("error line is blank or padded")
    size = len(message)
    if size < 1 or size > 180:
        raise ValueError(f"error line runs {size} chars; gate allows 1-180")
    message.encode("utf-8")
    return message


def save_entry(message):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as sink:
            sink.write(message)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as sink:
            sink.write(message)
    return path


def launch():
    line = guard_length(build_error_line())
    saved_at = save_entry(line)
    print(f"entry ready: {len(line)} chars at {saved_at}")
    return 0


if __name__ == "__main__":
    sys.exit(launch())
