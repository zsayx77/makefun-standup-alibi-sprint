#!/usr/bin/env python3
"""Standup Alibi Sprint: one deadpan line, toddler vs. laptop password."""
import os

ENTRY = "Sorry I missed standup \u2014 my toddler changed my laptop password to 'dinosaur' and then forgot how to spell dinosaur."

# Gate: /output/entry.txt must be UTF-8 text of 1-180 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "entry must be 1-180 chars"

def main():
    # The harness passes /output as MAKEFUN_OUTPUT_DIR; fall back to the
    # documented path so a local run without the env var still works.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
