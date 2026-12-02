#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line, the funniest excuse an alarm clock can give for failing
to wake its owner, to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the
same bytes on every run.

The line is the excuse itself, spoken by the clock in the first person:
it rang, it trusted the owner's "five more minutes", and it has now done
so for the 214th morning in a row. The specific count is the joke's
payoff, and it lands on the last few words.
"""
import os
import sys

LINE = (
    "I rang. You mumbled 'five more minutes' and I believed you, "
    "for the 214th morning in a row."
)

MIN_CHARS = 1
MAX_CHARS = 100


def build_entry():
    """Encode the line and enforce the gate: 1-100 chars, one line."""
    data = LINE.encode("utf-8")
    if not MIN_CHARS <= len(data) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(data)}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if LINE != LINE.strip():
        raise ValueError("entry must not have leading or trailing space")
    return data


def main():
    try:
        data = build_entry()
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != LINE:
        print("verification failed: text mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
