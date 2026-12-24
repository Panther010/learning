#!/usr/bin/env python3
"""Step 3: carry out move_plan.csv. Nothing is permanently deleted.

    python3 apply.py move_plan.csv            # dry run: only shows what would happen
    python3 apply.py move_plan.csv --apply    # do it
    python3 apply.py --undo undo_xxx.csv      # put everything back
"""
import argparse
import csv
import hashlib
import shutil
from collections import Counter
from datetime import datetime
from pathlib import Path

TRASH = Path.home() / "_to_delete"   # "delete" rows are moved here


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def free_name(target, taken):
    """Never overwrite: add _2, _3 ... if the name is in use."""
    new, n = target, 2
    while new.exists() or str(new).lower() in taken:
        new = target.with_name(f"{target.stem}_{n}{target.suffix}")
        n += 1
    taken.add(str(new).lower())
    return new


def trash_path(src):
    try:
        return TRASH / src.relative_to(Path.home())
    except ValueError:
        return TRASH / src.name


def build_jobs(plan):
    """Check every row BEFORE anything moves."""
    with open(plan, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    action_of = {r["source"]: r["action"].strip().lower() for r in rows}
    jobs, skipped, taken = [], [], set()
    for r in rows:
        action, src = r["action"].strip().lower(), Path(r["source"])
        if action not in ("move", "delete"):
            continue
        if not src.exists():
            skipped.append((src, "not found (already moved, or renamed)"))
            continue
        if action == "move":
            if not r["destination"].strip():
                skipped.append((src, "no destination"))
                continue
            target = Path(r["destination"].strip()).expanduser()
            if target == src:
                continue
            if not target.is_absolute() or src in target.parents:
                skipped.append((src, "invalid destination"))
                continue
        else:
            keeper_text = r.get("duplicate_of", "").strip()
            if keeper_text:
                keeper = Path(keeper_text)
                if action_of.get(keeper_text) == "delete" or not keeper.is_file():
                    skipped.append((src, "copy to keep is missing or also marked delete"))
                    continue
                if not src.is_file() or digest(src) != digest(keeper):
                    skipped.append((src, "NOT identical to the other copy, left in place"))
                    continue
            target = trash_path(src)
        jobs.append((action, src, free_name(target, taken)))
    return jobs, skipped


def run(plan, apply):
    jobs, skipped = build_jobs(plan)
    log = Path(f"undo_{datetime.now():%Y%m%d_%H%M%S}.csv").resolve()
    done = Counter()
    if apply and jobs:
        with open(log, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(["from", "to"])
            for action, src, target in jobs:
                try:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    if target.exists():
                        raise OSError("target already exists")
                    shutil.move(str(src), str(target))
                    writer.writerow([src, target])
                    f.flush()   # keep the log complete even if interrupted
                    done[action] += 1
                except OSError as e:
                    skipped.append((src, str(e)))
    else:
        for action, src, target in jobs:
            print(f"{action.upper():6} {src}\n       -> {target}")
            done[action] += 1

    if skipped:
        print("\nSkipped:")
        for src, why in skipped:
            print(f"  {src}: {why}")
    word = "Done" if apply else "DRY RUN, nothing changed. Would do"
    print(f"\n{word}: {done['move']} moves, {done['delete']} to {TRASH}, "
          f"{len(skipped)} skipped")
    if apply and jobs:
        print(f"Undo log: {log}")


def undo(log):
    with open(log, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    restored = 0
    for r in reversed(rows):
        old, new = Path(r["from"]), Path(r["to"])
        if new.exists() and not old.exists():
            old.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(new), str(old))
            restored += 1
        else:
            print(f"Cannot restore: {new}")
    print(f"Restored {restored} of {len(rows)}")


def main():
    ap = argparse.ArgumentParser(description="Apply or undo a move plan.")
    ap.add_argument("plan", nargs="?", default="move_plan.csv")
    ap.add_argument("--apply", action="store_true", help="really move files")
    ap.add_argument("--undo", metavar="LOG", help="reverse an earlier run")
    args = ap.parse_args()
    if args.undo:
        undo(args.undo)
    else:
        run(args.plan, args.apply)


if __name__ == "__main__":
    main()