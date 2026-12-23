#!/usr/bin/env bash
# Build the v7.3 preprint PDF from paper/PAPER_v7.3_2026-12-23.md (pandoc + xelatex, DejaVu fonts).
# Usage (from repo root): bash paper/build_v7.3.sh [out.pdf]   default -> paper/Giza_SAR_Doppler_Reproduction_v7.3.pdf
# Long repository paths get LaTeX break points (build-time only; the markdown source is unchanged).
set -euo pipefail
cd "$(dirname "$0")"
# Second use: bash paper/build_v7.3.sh supplement   -> paper/Giza_SAR_Doppler_Reproduction_v7.3_Supplement.pdf
if [ "${1:-}" = supplement ]; then SRC=SUPPLEMENT_v7.3_2026-12-23.md; OUT=Giza_SAR_Doppler_Reproduction_v7.3_Supplement.pdf
else SRC=PAPER_v7.3_2026-12-23.md; OUT=${1:-Giza_SAR_Doppler_Reproduction_v7.3.pdf}; fi
export SRC
TMP=$(mktemp -d)
python3 - "$TMP/paper.md" <<'PY'
import os, re, sys
s = open(os.environ["SRC"], encoding="utf-8").read()
def brk(m):
    return re.sub(r'([_/\-.])', r'\1\\allowbreak{}', m.group(0))
# repository paths and long identifiers outside code spans / links
s = re.sub(r'(?<!\]\()(?<![`/\w])(?:runs|docs|src|paper|second_analysis)/[\w./*\-…]+', brk, s)
s = re.sub(r'(?<!\]\()(?<![`/\w{])[\w]*(?:UMBRA|CAPELLA)[\w.\-]*', brk, s)
s = re.sub(r'(?<![`/\w{])[A-Za-z][\w.]*_[\w.]{8,}', lambda m: m.group(0) if 'allowbreak' in m.group(0) else re.sub(r'([_.])', r'\1\\allowbreak{}', m.group(0)), s)
# subscripts for the few symbols written with an underscore in the markdown source
s = re.sub(r'(λ|K|\bN|\bv|f\(z\)|\bC|B|\br|θ|φ)_(s|z|D|r|k|ij)(?=z?\b)', r'\1~\2~', s)
# keep a table caption with its table; wider first column in tables 4 and 7
s = re.sub(r'(?m)^(\*Table S?\d)', r'\\needspace{9\\baselineskip}\n\n\1', s)
s = s.replace(r'\needspace{9\baselineskip}'+'\n\n*Table 7 ', r'\needspace{16\baselineskip}'+'\n\n*Table 7 ')
s = s.replace('| | 02-07 | 02-08 | 03-08 |\n|---|---|---|---|', '| | 02-07 | 02-08 | 03-08 |\n|---------|----|----|----|')
s = s.replace('8 px |\n|---|---|---|---|---|', '8 px |\n|-------|-----|--|-----|-------|')
s = re.sub(r'(?m)^(## S1[56]\. )', r'\\newpage\n\n\1', s)
open(sys.argv[1], "w", encoding="utf-8").write(s)
PY
pandoc "$TMP/paper.md" -f markdown+raw_tex -o "$OUT" \
  --pdf-engine=xelatex --resource-path=.:..:../docs/figures \
  -V mainfont="DejaVu Serif" -V monofont="DejaVu Sans Mono" -V fontsize=10pt \
  -V geometry:margin=2.2cm -V colorlinks=true -V linkcolor=blue -V urlcolor=blue \
  -V header-includes='\usepackage{etoolbox}\AtBeginEnvironment{longtable}{\footnotesize}\AtBeginEnvironment{quote}{\small}\setlength{\emergencystretch}{3em}\usepackage{xurl}\usepackage{needspace}' \
  --shift-heading-level-by=-1
rm -rf "$TMP"
echo "-> $OUT"
