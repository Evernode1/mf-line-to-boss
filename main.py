#!/usr/bin/env python3
"""Entry for make.fun bounty u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# The deleted draft, finally sent: final_v7_REAL at 6 p.m. on Friday.

ENTRY = "You renamed my file final_v7_REAL at 6 p.m. on Friday and called it 'a quick question' — so I updated my résumé in the same font."
MAX_CHARS = 200

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
