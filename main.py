#!/usr/bin/env python3
"""Write the bundled one-line roast to the grader's output directory.

The roast is written in advance and shipped in this repository as
``entry.txt``. This program only copies it: it needs no network, no
third-party packages and no fonts, because the scoring sandbox is a
bare Python 3.13 image with the repository mounted read-only.

The copy is written to a temporary file in the output directory and
then moved into place, so a failed run never leaves a half-written
``entry.txt`` behind. After the move the program hashes both files
and refuses to report success unless the copy is byte-for-byte
identical to the bundled original.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.txt"
CHUNK = 1024 * 1024

# SHA-256 of the bundled entry.txt, recorded when the roast was
# finished. The program checks the shipped file against it before
# copying, so a damaged or swapped line can never be submitted
# silently as this entry.
EXPECTED_SHA256 = "b67985b53448e551a5f8cfda1a03a96728956d215302518d6aab00aa5153cf55"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main(argv=None):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print("error: bundled %s is missing" % SOURCE_NAME, file=sys.stderr)
        return 2

    if sha256_of(source) != EXPECTED_SHA256:
        print("error: bundled %s does not match its recorded hash"
              % SOURCE_NAME, file=sys.stderr)
        return 1

    # Mirror the scorer's gate before copying: the entry must be
    # UTF-8 text of 1 to 180 characters, a single line, and not only
    # whitespace. A line that fails the gate can never be judged, so
    # refuse loudly here instead of submitting a doomed entry.
    with open(source, "rb") as handle:
        raw = handle.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("error: bundled %s is not valid UTF-8" % SOURCE_NAME,
              file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 180 or text.strip() == "" or "\n" in text:
        print("error: bundled %s fails the 1-180 char single-line gate"
              % SOURCE_NAME, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)
    staging = target + ".tmp"

    shutil.copyfile(source, staging)
    os.replace(staging, target)

    size = os.path.getsize(target)
    if size == 0:
        print("error: copied entry.txt is empty", file=sys.stderr)
        return 1
    if sha256_of(target) != EXPECTED_SHA256:
        print("error: copied entry.txt does not match the original",
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, size, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
