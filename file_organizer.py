#!/usr/bin/env python3
"""Organize files in a directory into subfolders by extension."""

import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic", ".svg"},
    "documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".rtf", ".odt"},
    "spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "archives": {".zip", ".tar", ".gz", ".7z", ".rar"},
    "audio": {".mp3", ".wav", ".flac", ".aac", ".m4a"},
    "video": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "code": {".py", ".js", ".ts", ".sh", ".html", ".css", ".json", ".yaml", ".yml"},
}


def category_for(path: Path) -> str:
    suffix = path.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if suffix in extensions:
            return name
    return "other"


def organize(directory: Path, dry_run: bool = False) -> int:
    moved = 0
    for entry in sorted(directory.iterdir()):
        if not entry.is_file() or entry.name.startswith("."):
            continue
        target_dir = directory / category_for(entry)
        target = target_dir / entry.name
        if target.exists():
            print(f"skip (exists): {entry.name}")
            continue
        print(f"{entry.name} -> {target_dir.name}/")
        if not dry_run:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(entry), str(target))
        moved += 1
    return moved


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", default=".", help="directory to organize")
    parser.add_argument("--dry-run", action="store_true", help="show what would move without moving")
    args = parser.parse_args()
    moved = organize(Path(args.directory).expanduser().resolve(), args.dry_run)
    print(f"{'Would move' if args.dry_run else 'Moved'} {moved} file(s).")


if __name__ == "__main__":
    main()
