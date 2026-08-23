#!/bin/bash
# Setup script for Apropos UI
# Installs dependencies and prepares the project to run.

set -e  # exit immediately if a command fails

echo "== Apropos UI Setup =="

# --- 1. Detect package manager ---
if command -v apt >/dev/null 2>&1; then
    PM="apt"
elif command -v dnf >/dev/null 2>&1; then
    PM="dnf"
elif command -v pacman >/dev/null 2>&1; then
    PM="pacman"
else
    echo "Could not detect a supported package manager (apt/dnf/pacman)."
    echo "Please install Python 3, PyGObject (GTK3 bindings), and git manually."
    exit 1
fi

echo "Detected package manager: $PM"

# --- 2. Install dependencies ---
echo "Installing dependencies (you may be asked for your password)..."

case "$PM" in
    apt)
        sudo apt update
        sudo apt install -y python3 python3-gi gir1.2-gtk-3.0 git
        ;;
    dnf)
        sudo dnf install -y python3 python3-gobject gtk3 git
        ;;
    pacman)
        sudo pacman -Sy --noconfirm python python-gobject gtk3 git
        ;;
esac

# --- 3. Make sure the bash script is executable ---
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SEARCHER="$SCRIPT_DIR/Scripts/Searcher.sh"

if [ -f "$SEARCHER" ]; then
    chmod +x "$SEARCHER"
    echo "Made $SEARCHER executable."
else
    echo "Warning: could not find $SEARCHER — check the path is correct."
fi

# --- 4. Done ---
echo ""
echo "Setup complete!"
echo "Run the app with:"
echo "  cd \"$SCRIPT_DIR/Main\" && python3 main.py"
