import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".md", ".xlsx", ".csv", ".pptx"},
    "Videos": {".mp4", ".mov", ".mkv", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".yml", ".yaml"},
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"


def organize_folder(target: Path, dry_run: bool = False) -> None:
    if not target.exists() or not target.is_dir():
        raise FileNotFoundError(f"Folder not found: {target}")

    moved = 0
    for item in target.iterdir():
        if item.is_dir() or item.name.startswith("."):
            continue

        category = get_category(item.suffix)
        dest_dir = target / category
        dest_path = dest_dir / item.name

        if dry_run:
            print(f"[DRY RUN] {item.name} -> {category}/")
        else:
            dest_dir.mkdir(exist_ok=True)
            if dest_path.exists():
                dest_path = dest_dir / f"{item.stem}_copy{item.suffix}"
            shutil.move(str(item), str(dest_path))
            print(f"Moved: {item.name} -> {category}/")
        moved += 1

    print(f"\nDone. {moved} file(s) processed.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organize files in a folder by file type."
    )
    parser.add_argument("path", help="Path to the folder to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving any files",
    )
    args = parser.parse_args()
    organize_folder(Path(args.path).expanduser(), dry_run=args.dry_run)


if __name__ == "__main__":
    main()
