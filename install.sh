#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="${REPO_DIR:-$HOME/DownloadsSorter}"
mkdir -p "$REPO_DIR/scripts"

# Copy script
cp -f "scripts/sort_downloads.py" "$REPO_DIR/scripts/"
chmod +x "$REPO_DIR/scripts/sort_downloads.py"

# Install LaunchAgent
mkdir -p "$HOME/Library/LaunchAgents"
sed "s|/Users/USERNAME|$HOME|g" launchd/com.user.sortdownloads.plist > "$HOME/Library/LaunchAgents/com.user.sortdownloads.plist"
launchctl load -w "$HOME/Library/LaunchAgents/com.user.sortdownloads.plist" || true

echo "Installed. Place Automator Folder Action to call:"
echo "/usr/bin/python3 \"$REPO_DIR/scripts/sort_downloads.py\" \"$@\""
