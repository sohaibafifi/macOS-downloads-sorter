#!/usr/bin/env python3
import os, sys, time, shutil

DOWNLOADS = os.path.expanduser("~/Downloads")

DESTS = {
    "Apps": os.path.join(DOWNLOADS, "Apps"),
    "Disk Images": os.path.join(DOWNLOADS, "Disk Images"),
    "Docs": os.path.join(DOWNLOADS, "Docs"),
    "Old": os.path.join(DOWNLOADS, "Old"),
}

APP_EXTS = {".pkg", ".mpkg", ".ipa"}  # .app is a bundle (dir), handled separately
DISK_IMAGE_EXTS = {".dmg", ".iso"}
DOC_EXTS = {
    ".pdf", ".doc", ".docx", ".rtf", ".txt", ".md",
    ".ppt", ".pptx", ".key",
    ".xls", ".xlsx", ".numbers",
    ".pages", ".csv", ".tex"
}

DOCS_AFTER_DAYS = 2
OLD_AFTER_DAYS = 7

def ensure_dirs():
    for p in DESTS.values():
        os.makedirs(p, exist_ok=True)

def is_hidden(path):
    return os.path.basename(path).startswith(".")

def age_days(path, now=None):
    if now is None:
        now = time.time()
    try:
        mtime = os.path.getmtime(path)
    except FileNotFoundError:
        return 0
    return (now - mtime) / 86400.0

def is_app(path):
    name = os.path.basename(path)
    if name.endswith(".app") and os.path.isdir(path):
        return True
    ext = os.path.splitext(name)[1].lower()
    return ext in APP_EXTS

def is_disk_image(path):
    ext = os.path.splitext(path)[1].lower()
    return ext in DISK_IMAGE_EXTS

def is_doc(path):
    ext = os.path.splitext(path)[1].lower()
    return ext in DOC_EXTS

def is_destination_dir(path):
    return os.path.abspath(path) in map(os.path.abspath, DESTS.values())

def unique_target(dst_dir, name):
    base, ext = os.path.splitext(name)
    candidate = os.path.join(dst_dir, name)
    n = 2
    while os.path.exists(candidate):
        candidate = os.path.join(dst_dir, f"{base} ({n}){ext}")
        n += 1
    return candidate

def safe_move(src, dst_dir):
    os.makedirs(dst_dir, exist_ok=True)
    target = unique_target(dst_dir, os.path.basename(src))
    shutil.move(src, target)
    print(f"Moved: {src} -> {target}")

def classify_and_move(path, now):
    if not os.path.exists(path):
        return
    if is_hidden(path):
        return
    if is_destination_dir(path):
        return
    if os.path.abspath(os.path.dirname(path)) in map(os.path.abspath, DESTS.values()):
        return

    if is_app(path):
        safe_move(path, DESTS["Apps"])
        return
    if is_disk_image(path):
        safe_move(path, DESTS["Disk Images"])
        return

    if is_doc(path) and age_days(path, now) >= DOCS_AFTER_DAYS:
        safe_move(path, DESTS["Docs"])
        return

    if age_days(path, now) >= OLD_AFTER_DAYS:
        safe_move(path, DESTS["Old"])
        return

def sweep_folder(targets):
    now = time.time()
    for p in targets:
        classify_and_move(p, now)

    try:
        entries = [os.path.join(DOWNLOADS, e) for e in os.listdir(DOWNLOADS)]
    except FileNotFoundError:
        return
    for p in entries:
        classify_and_move(p, now)

def main():
    ensure_dirs()
    targets = [p for p in sys.argv[1:] if os.path.exists(p)]
    sweep_folder(targets)

if __name__ == "__main__":
    main()
