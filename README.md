# python-toolbox

Small, dependency-free Python utilities for everyday file and data tasks.

## Scripts

### file_organizer.py

Organize files in a directory into subfolders by extension.

```bash
python3 file_organizer.py ~/Downloads --dry-run
python3 file_organizer.py ~/Downloads
```

### batch_rename.py

Rename files in a directory with a prefix and sequential numbering.

```bash
python3 batch_rename.py ./photos --prefix trip --ext .jpg --dry-run
python3 batch_rename.py ./photos --prefix trip --ext .jpg
```

## Requirements

Python 3.8+ and the standard library only.

## License

MIT
