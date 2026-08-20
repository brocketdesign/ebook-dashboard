#!/usr/bin/env bash
# Launch the PDF dashboard. Rebuilds the manifest first, then serves on :8000.
set -e
cd "$(dirname "$0")"
python3 build-manifest.py
PORT="${1:-8000}"
URL="http://localhost:$PORT/index.html"
echo "Serving dashboard at $URL  (Ctrl+C to stop)"
# open the browser (macOS), ignore if not available
(command -v open >/dev/null && sleep 1 && open "$URL") &
python3 -m http.server "$PORT"
