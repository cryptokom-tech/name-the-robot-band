"""Name the Robot Band — make.fun entry.

Writes one funny robot band name plus a few words on its hit song to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text of 1 to 200 characters, not only white space.
The entry is validated before writing; the program exits 1 if it ever
fails the gate, so a bad edit can never ship silently.
"""

import os
import sys

ENTRY = "The Metalheads — hit single 'Headbanging Until Something Loosens'."


def valid(text: str) -> bool:
    if not 1 <= len(text) <= 200:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main() -> int:
    if not valid(ENTRY):
        print("entry fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
