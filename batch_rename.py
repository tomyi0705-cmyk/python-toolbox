#!/usr/bin/env python3
"""Batch rename files in a directory using a prefix and sequential numbering."""

import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", help="directory containing the files")
    parser.add_argument("--prefix", default="file", help="new file name prefix")
    parser.add_argument("--start", type=int, default=1, help="starting number")
    parser.add_argument("--ext", default="", help="only rename files with this extension (e.g. .jpg)")
    parser.add_argument("--dry-run", action="store_true", help="show renames without applying them")
    args = parser.parse_args()

    directory = Path(args.directory).expanduser().resolve()
    files = sorted(p for p in directory.iterdir() if p.is_file() and not p.name.startswith("."))
    if args.ext:
        files = [p for p in files if p.suffix.lower() == args.ext.lower()]

    for index, path in enumerate(files, start=args.start):
        new_name = f"{args.prefix}_{index:03d}{path.suffix}"
        target = path.with_name(new_name)
        print(f"{path.name} -> {new_name}")
        if not args.dry_run:
            path.rename(target)


if __name__ == "__main__":
    main()
