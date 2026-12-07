#!/usr/bin/env bash
# Render the HTML resume to PDF, day and night, with headless Chrome.
#   ./build_pdf.sh
# Set CHROME=/path/to/chrome to pick the browser; otherwise the first one found is used.
set -euo pipefail
cd "$(dirname "$0")"

NAME=Neelan_Pather_FIA_CERA_Actuary_Data_Science_Manager

CHROME="${CHROME:-$(
  ls -d "$HOME"/.cache/ms-playwright/chromium_headless_shell-*/chrome-*/chrome-headless-shell 2>/dev/null | sort -V | tail -1 ||
  true
)}"
[ -n "$CHROME" ] || CHROME="$(command -v chromium || command -v chromium-browser || command -v google-chrome || true)"
[ -n "$CHROME" ] || { echo "No Chrome/Chromium found. Set CHROME=/path/to/chrome." >&2; exit 1; }

render() { # mode, output
  "$CHROME" --headless --no-sandbox --disable-gpu --no-pdf-header-footer \
    --virtual-time-budget=4000 --print-to-pdf="$2" \
    "file://$PWD/$NAME.html?theme=$1" 2>/dev/null
  echo "Built $2"
}

render day   "$NAME.pdf"
render night "${NAME}_Night.pdf"
