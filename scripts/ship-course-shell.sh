#!/usr/bin/env bash
# usage: scripts/ship-course-shell.sh <course id> <Page.html> <asset version>
# Runs every generated step for one course: CSS/JS widening, page conversion, Formula Help entries, readable equation text, new ?v=.
set -eo pipefail
cd "$(dirname "$0")/.."
python3 scripts/extend-shell-css.py "$1" | tail -1
python3 scripts/apply-course-shell.py "$1" | tail -1
python3 scripts/add-formula-help.py "$1" | tail -1
python3 scripts/fix-eqtext.py "$2" > /dev/null
python3 scripts/bump-course-assets.py "$3" "$2" > /dev/null
python3 /tmp/anchors.py "$2" */"$2" 2>/dev/null | tail -1 || true
