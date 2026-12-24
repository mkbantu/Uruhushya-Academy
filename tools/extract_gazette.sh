#!/usr/bin/env bash
# Extract the three language columns of the Official Gazette PDF.
# Requires pdftotext (poppler-utils). Only needed when regenerating the
# extracted text files; the committed txt files work on Windows without it.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PDF="${1:-$ROOT/docs/gazette/official-gazette-road-traffic-law-2015.pdf}"
OUT="${2:-$ROOT/docs/gazette/extracted}"

mkdir -p "$OUT"

# Column edges measured from `pdftotext -bbox`:
# Kinyarwanda x=60..285, English x=285..512, French x=512..750.
pdftotext -x 60  -y 60 -W 225 -H 760 -layout "$PDF" "$OUT/gazette-rw.txt"
pdftotext -x 285 -y 60 -W 227 -H 760 -layout "$PDF" "$OUT/gazette-en.txt"
pdftotext -x 512 -y 60 -W 238 -H 760 -layout "$PDF" "$OUT/gazette-fr.txt"

echo "Extracted RW, EN and FR columns into $OUT"
