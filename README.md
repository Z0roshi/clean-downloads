# clean-downloads

A lightweight, zero-dependency Python CLI tool that sorts cluttered folders (like `Downloads`) into clean subfolders by file type.

## Features
- **Zero dependencies:** Uses only Python's standard library (`pathlib`, `shutil`, `argparse`).
- **Safe preview:** Includes a `--dry-run` flag to check what will move before touching any files.
- **Simple categories:** Automatically groups Images, Documents, Videos, Audio, Archives, Code, and Other.
- **Duplicate protection:** Avoids overwriting files if a name already exists in the destination folder.

## Usage

Preview changes without moving anything:
```bash
python organizer.py ~/Downloads --dry-run
