#!/usr/bin/env python3
"""Step 1: list files and metadata into a CSV. Read-only: nothing is moved or changed.

    python scan.py                          # scan the default folders
    python scan.py --include D:/Data ~/Work # scan only these folders
    python scan.py --omit ~/Documents/Taxes # also leave these out
"""
import argparse
import csv
import os
import platform
import stat
from collections import Counter
from datetime import datetime
from pathlib import Path

# ---------------- settings: edit as needed ----------------
DEFAULT_FOLDERS = ["Downloads", "Desktop", "Documents", "Pictures",
                   "Movies", "Videos", "Music"]          # under your home folder
OMIT_PATHS = []   # e.g. ["~/Documents/MyCode", "D:/Software"]

# folder names never entered (lower case)
OMIT_NAMES = {"node_modules", "venv", "env", "__pycache__", "site-packages",
              "appdata", "library", "applications", "program files",
              "program files (x86)", "programdata", "windows", "$recycle.bin",
              "system volume information"}

# a subfolder containing any of these is a coding project
PROJECT_MARKERS = {".git", "package.json", "pyproject.toml", "setup.py", "pom.xml",
                   "build.sbt", "build.gradle", "cargo.toml", "go.mod",
                   "requirements.txt", ".venv", ".idea", ".vscode"}

# Mac "folders" that are really apps or libraries
BUNDLES = (".app", ".photoslibrary", ".musiclibrary", ".tvlibrary",
           ".imovielibrary", ".fcpbundle", ".framework", ".pkg")

SKIP_FILES = {"desktop.ini", "thumbs.db"}
# ----------------------------------------------------------

FIELDS = ["type", "root", "folder", "name", "extension", "size_bytes",
          "created", "modified", "note", "path"]


def full_path(p):
    return Path(p).expanduser().resolve()


def default_roots():
    home = Path.home()
    bases = [home] + sorted(home.glob("OneDrive*"))   # Windows may redirect here
    return [b / n for b in bases for n in DEFAULT_FOLDERS if (b / n).is_dir()]


def is_hidden(name, info):
    attrs = getattr(info, "st_file_attributes", 0)    # Windows only
    return name.startswith((".", "~$")) or bool(attrs & (2 | 4))  # hidden, system


def is_link(entry, info):
    junction = getattr(info, "st_reparse_tag", 0) == getattr(
        stat, "IO_REPARSE_TAG_MOUNT_POINT", -1)
    return entry.is_symlink() or junction


def when(ts):
    try:
        return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")
    except (OverflowError, OSError, ValueError):
        return ""


def row(kind, root, path, info=None, note=""):
    created = modified = size = ""
    if info:
        born = getattr(info, "st_birthtime", None)    # Mac, newer Windows
        if born is None and os.name == "nt":
            born = info.st_ctime
        created = when(born) if born is not None else ""
        modified = when(info.st_mtime)
        size = info.st_size if kind == "file" else ""
    return {"type": kind, "root": str(root), "folder": str(path.parent),
            "name": path.name,
            "extension": path.suffix.lower() if kind == "file" else "",
            "size_bytes": size, "created": created, "modified": modified,
            "note": note, "path": str(path)}


def skip_reason(path, names):
    lower = {n.lower() for n in names}
    if path.name.lower() in OMIT_NAMES:
        return "software/system folder"
    if path.name.lower().endswith(BUNDLES):
        return "app or library bundle"
    if lower & PROJECT_MARKERS:
        return "coding project"
    if any(n.endswith(".dll") for n in lower) or "unins000.exe" in lower:
        return "installed software"
    return ""


def scan(root, omit):
    stack = [root]
    while stack:
        folder = stack.pop()
        try:
            with os.scandir(folder) as it:
                entries = list(it)
        except OSError as e:
            yield row("error", root, folder, note=str(e))
            continue

        if folder != root:   # folders you chose yourself are always scanned
            reason = skip_reason(folder, [e.name for e in entries])
            if reason:
                yield row("skipped_folder", root, folder, note=reason)
                continue

        for entry in entries:
            path = Path(entry.path)
            try:
                info = entry.stat(follow_symlinks=False)
                if is_link(entry, info) or is_hidden(entry.name, info):
                    continue
                if path in omit:
                    yield row("skipped_folder", root, path, note="omitted by you")
                elif entry.is_dir(follow_symlinks=False):
                    stack.append(path)
                elif entry.name.lower() not in SKIP_FILES:
                    yield row("file", root, path, info)
            except OSError as e:
                yield row("error", root, path, note=str(e))


def main():
    ap = argparse.ArgumentParser(description="Make a file inventory CSV.")
    ap.add_argument("--include", nargs="+", help="scan only these folders")
    ap.add_argument("--omit", nargs="+", default=[], help="folders/files to leave out")
    args = ap.parse_args()

    omit = {full_path(p) for p in OMIT_PATHS + args.omit}
    wanted = [full_path(p) for p in (args.include or default_roots())]
    roots = []
    for r in sorted(set(wanted), key=lambda p: len(p.parts)):
        if not r.is_dir():
            print(f"Not found, ignored: {r}")
        elif r not in omit and not any(x in r.parents for x in roots):
            roots.append(r)
    if not roots:
        raise SystemExit("No folders to scan.")

    out = Path(f"inventory_{platform.node().split('.')[0] or 'pc'}_"
               f"{datetime.now():%Y%m%d_%H%M%S}.csv").resolve()
    counts, total, types = Counter(), 0, Counter()
    with open(out, "w", newline="", encoding="utf-8-sig", errors="replace") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for root in roots:
            print(f"Scanning {root} ...")
            for r in scan(root, omit):
                if Path(r["path"]) == out:
                    continue
                writer.writerow(r)
                counts[r["type"]] += 1
                if r["type"] == "file":
                    total += r["size_bytes"]
                    types[r["extension"] or "(none)"] += 1

    print(f"\nFiles: {counts['file']}  Size: {total / 1024**3:.2f} GB")
    print(f"Skipped folders: {counts['skipped_folder']}  Errors: {counts['error']}")
    print("Top types:", ", ".join(f"{e} {n}" for e, n in types.most_common(10)))
    print(f"Report: {out}")


if __name__ == "__main__":
    main()