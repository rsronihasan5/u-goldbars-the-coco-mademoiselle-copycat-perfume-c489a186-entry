#!/usr/bin/env python3
"""Write the Citrus Veil perfume recipe to /output/entry.txt.

Stdlib only. Cleans only the CONTENTS of /output (never the directory
itself), then writes the exact entry text and validates the 1-800
character gate from the kit rules.
"""
import os
import shutil
import sys

ENTRY = """Citrus Veil — Coco Mademoiselle-inspired spray (30 ml, ~15%)
Need: 30 ml amber spray bottle, funnel, perfumer's alcohol, oils below.
1. Base first: 8 drops patchouli, 4 vetiver, 8 vanilla fragrance oil, 10 white-musk fragrance oil. Swirl 10 sec — base-up building stops patchouli swallowing the rose.
2. Heart: 12 drops May-rose fragrance oil, 10 jasmine fragrance oil, 8 lychee fragrance oil. Swirl.
3. Top: 14 drops Sicilian sweet orange, 14 bergamot FCF (sun-safe) — the signature. Keep 4 orange drops back.
4. Add 25 ml perfumer's alcohol, cap, shake 30 sec. Rest 24 hours dark, shaking once, then add the saved orange drops as a fresh veil. Usable same evening too.
5. Patch-test wrist, wait 1 hour. Flammable: keep from flames. Not an exact dupe — same bright-rose, clean-musk mood."""


def main() -> int:
    if not (1 <= len(ENTRY) <= 800) or not ENTRY.strip():
        print(f"entry length {len(ENTRY)} outside 1-800 gate", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
