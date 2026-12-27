"""Emit the New Year's Day out-of-office reply the judge will read.

The whole entry is one sentence. This program's only job is to place it,
byte for byte, at entry.txt inside the output directory the harness
points to, and to refuse loudly if the text ever drifts outside the
published gate (UTF-8, 1-280 characters, a single line).
"""

import os

REPLY = (
    "I am out of office for New Year's Day, and this auto-reply forwards "
    "urgent mail to my mother, who by 9am had answered three of you, "
    "asked two about grandchildren, and promoted one of you to family."
)


def check_gate(text):
    if not text.strip():
        raise SystemExit("reply must not be only white space")
    if not 1 <= len(text) <= 280:
        raise SystemExit("reply must be 1-280 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("reply must be a single line")
    text.encode("utf-8")


def main():
    check_gate(REPLY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REPLY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
