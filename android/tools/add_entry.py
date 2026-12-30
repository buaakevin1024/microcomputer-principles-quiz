#!/usr/bin/env python3
"""Append a single ZIP entry (used to put classes.dex into an aapt2 APK)."""
import sys
from zipfile import ZIP_DEFLATED, ZipFile


def main() -> int:
    if len(sys.argv) != 4:
        print("usage: add_entry.py <archive.apk> <source-file> <entry-name>")
        return 2
    archive, source, entry_name = sys.argv[1:4]
    with ZipFile(archive, "a", compression=ZIP_DEFLATED) as zf:
        if entry_name in zf.namelist():
            print(f"[ERROR] entry already exists: {entry_name}")
            return 1
        zf.write(source, entry_name)
    print(f"added {entry_name} ({source})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
