# macOS Downloads Sorter (Automator Folder Action)

A tiny Python script plus setup instructions to auto-sort your **~/Downloads** folder on macOS:
- **Apps** (`.app` bundles, `.pkg/.mpkg`, `.ipa`) → `Downloads/Apps/` immediately
- **Disk images** (`.dmg`, `.iso`) → `Downloads/Disk Images/` immediately
- **Documents** (PDF/Office/TXT/MD/CSV/TEX…) **older than 2 days** → `Downloads/Docs/`
- **Other items** **older than 7 days** → `Downloads/Old/`

Name collisions are handled by appending ` (2)`, ` (3)`, …

## Quick Start (Automator Folder Action)

1. Open **Automator** → **New Document** → **Folder Action**.  
2. Top of window: set **“Folder Action receives files and folders added to:”** → **Downloads**  
   (FR macOS: **« L’action de dossier reçoit les fichiers et dossiers ajoutés à : »** → **Téléchargements**)
3. Add **Run Shell Script** action. Set:
   - **Shell**: `/bin/zsh` (or `/bin/bash`)
   - **Pass input**: **as arguments**
4. Paste the following in the script box:
   ```bash
   /usr/bin/python3 "$HOME/DownloadsSorter/scripts/sort_downloads.py" "$@"
   ```
5. Save workflow as **Sort Downloads**.  
6. Place this repo somewhere permanent, e.g. `~/DownloadsSorter`, and ensure the path in step 4 matches.

> On first run, macOS may prompt for permissions. If needed, grant **Automator** and **Finder** Full Disk Access (System Settings → Privacy & Security).

## Optional: Scheduled daily sweep (launchd)

1. Copy the script somewhere permanent and executable:
   ```bash
   mkdir -p ~/DownloadsSorter/scripts
   cp scripts/sort_downloads.py ~/DownloadsSorter/scripts/
   chmod +x ~/DownloadsSorter/scripts/sort_downloads.py
   ```
2. Install LaunchAgent (runs daily at 09:05):
   ```bash
   sed "s|/Users/USERNAME|$HOME|g" launchd/com.user.sortdownloads.plist >      ~/Library/LaunchAgents/com.user.sortdownloads.plist
   launchctl load ~/Library/LaunchAgents/com.user.sortdownloads.plist
   ```

## Uninstall

- Remove the Automator **Folder Action** from the Folder Actions Setup utility (Finder → Services → Folder Actions Setup…).
- Unload and delete the LaunchAgent:
  ```bash
  launchctl unload ~/Library/LaunchAgents/com.user.sortdownloads.plist
  rm ~/Library/LaunchAgents/com.user.sortdownloads.plist
  ```

## Tuning

- Edit `DOC_EXTS`, `APP_EXTS`, `DISK_IMAGE_EXTS` in `scripts/sort_downloads.py`.
- Change age thresholds: `DOCS_AFTER_DAYS=2`, `OLD_AFTER_DAYS=7`.

## License

MIT (see below).

---

## MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
