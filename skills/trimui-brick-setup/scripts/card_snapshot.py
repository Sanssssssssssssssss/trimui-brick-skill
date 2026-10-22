#!/usr/bin/env python3
"""Back up an explicit file list; verify a backup or the unchanged source. Python 3.11+."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import shutil
import sys


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def selected_path(root, name):
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise ValueError("Use a nonempty card-relative path with / separators")
    parts = name.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise ValueError(f"Ambiguous or escaping path: {name}")
    if any(part.endswith((" ", ".")) or any(c in part for c in '<>"|?*\x00') for part in parts):
        raise ValueError(f"Path spelling is unsafe on FAT/Windows: {name}")
    if PurePosixPath(name).is_absolute() or PureWindowsPath(name).drive:
        raise ValueError(f"Absolute path refused: {name}")
    path = root
    for part in parts:
        path = path / part
        if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
            raise ValueError(f"Link/junction refused: {name}")
    if not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f"Not a regular file inside root: {name}")
    return path


def checked_names(names):
    if not isinstance(names, list) or not names:
        raise ValueError("Expected a nonempty JSON array of relative file paths")
    if any(not isinstance(name, str) for name in names):
        raise ValueError("File paths must be strings")
    if len({name.casefold() for name in names}) != len(names):
        raise ValueError("Duplicate/case-colliding paths refused")
    return names


def backup(root, names, destination):
    root, destination = root.resolve(strict=True), destination.resolve()
    if destination.is_relative_to(root):
        raise ValueError("Place the backup outside the source root")
    if destination.exists():
        raise ValueError("Backup destination already exists; use a new directory")
    names = checked_names(names)
    sources = [(name, selected_path(root, name)) for name in names]
    records = [{"path": name, "bytes": path.stat().st_size, "sha256": digest(path)}
               for name, path in sources]
    destination.mkdir(parents=True, exist_ok=False)
    # A failed copy leaves a partial directory without a complete manifest.
    # Keep it for diagnosis; never overwrite an earlier snapshot to retry.
    for record, (_, source) in zip(records, sources):
        target = destination / "files" / record["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        if digest(target) != record["sha256"] or digest(source) != record["sha256"]:
            raise ValueError(f"Source changed or copy failed: {record['path']}")
    manifest = {"schema": 1, "complete": True, "files": records}
    (destination / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def verify(root, manifest):
    if manifest.get("schema") != 1 or manifest.get("complete") is not True:
        raise ValueError("Unsupported or incomplete snapshot")
    records = manifest.get("files", [])
    checked_names([entry["path"] for entry in records])
    for record in records:
        path = selected_path(root.resolve(strict=True), record["path"])
        if path.stat().st_size != record["bytes"] or digest(path) != record["sha256"]:
            raise ValueError(f"Content differs: {record['path']}")
    return len(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    make = commands.add_parser("backup")
    make.add_argument("--root", type=Path, required=True)
    make.add_argument("--files-from", type=Path, required=True)
    make.add_argument("--dest", type=Path, required=True)
    check = commands.add_parser("verify")
    check.add_argument("--root", type=Path, required=True)
    check.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "backup":
            names = json.loads(args.files_from.read_text("utf-8-sig"))
            result = backup(args.root, names, args.dest)
            print(json.dumps({"backed_up": len(result["files"]), "bytes": sum(x["bytes"] for x in result["files"]), "manifest": str(args.dest / "manifest.json")}))
        else:
            manifest = json.loads(args.manifest.read_text("utf-8-sig"))
            print(json.dumps({"verified": verify(args.root, manifest)}))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
