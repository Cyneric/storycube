# /// script
# requires-python = ">=3.10"
# dependencies = ["mutagen"]
# ///
"""Remove embedded cover pictures from MP3 files, in place.

Audio book chapters often carry the same 0.5-1 MB cover image in every
file. The box reads the whole ID3 tag from the SD card before it can play a
file, so each picture adds about 1.4 s of silence at every chapter change.
Text tags (title, track number) stay.

Run it on the copies on the SD card, not on your only copy:

    uv run tools/strip_covers.py E:/cards            # SD card mounted as E:
    uv run tools/strip_covers.py E:/cards --dry-run  # only report
"""

import argparse
from pathlib import Path

from mutagen.id3 import ID3, ID3NoHeaderError


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path, help="folder to scan, recursively")
    ap.add_argument("--dry-run", action="store_true", help="report only, change nothing")
    args = ap.parse_args()

    files = sorted(p for p in args.folder.rglob("*.mp3") if not p.name.startswith("."))
    changed = saved = 0
    for f in files:
        try:
            tags = ID3(f)
        except ID3NoHeaderError:
            continue
        pictures = tags.getall("APIC")
        if not pictures:
            continue
        size = sum(len(p.data) for p in pictures)
        if not args.dry_run:
            tags.delall("APIC")
            tags.save(f, padding=lambda info: 0)  # no padding, the box reads it too
        changed += 1
        saved += size
    verb = "would strip" if args.dry_run else "stripped"
    print(f"{len(files)} MP3s, {verb} pictures from {changed}, {saved / 1e6:.0f} MB")


if __name__ == "__main__":
    main()
