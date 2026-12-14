#!/bin/bash
# Rebuild, one process at a time. Run from anywhere with bash:
#   bash code/run_all.sh [all|download|process|frozen|post]
#   download  fetch waveforms + StationXML (~1.5 GB into raw/), then check completeness
#   process   preprocess + features (~1.7 GB into proc/, features into out/); needs empty proc/ and out/
#   frozen    the frozen analysis: select, calib, null, positive control, injections, validation,
#             control gate, target, Java control, physics, single-band fits
#   post      control gate, target, physics, and the post-hoc analyses (FREEZE_AMENDMENTS.md section 3;
#             posthoc_casy2019.py and posthoc_java.py added in v1.1.0)
# Needs Python 3.14 with requirements.txt (numpy, scipy, obspy). Set PYTHON=/path/to/python to choose it.
# Set REUSE=1 to allow running `process` over an existing proc/ or out/ (cached days are not revalidated).
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
PY="${PYTHON:-python3}"
STAGE="${1:-all}"
run() { (cd /tmp && "$PY" -I "$ROOT/code/$1" "${@:2}"); }   # -I and a neutral cwd: never import from raw/
sha() { if command -v shasum >/dev/null; then shasum -a 256 "$1" | cut -d' ' -f1; else sha256sum "$1" | cut -d' ' -f1; fi; }
need_sha() { [ -s "$1" ] || { echo "missing input: $1"; exit 1; }
             [ "$(sha "$1")" = "$2" ] || { echo "checksum mismatch: $1"; exit 1; }; }

CAT_SHA=2cdf356e4f75b71267414fcc5c0692d617ee943f08946c7ae3faf47d131113ac
COAST_SHA=6f75ae0e0de157b14946e2255eb1f5486d9a13819032e26d4610852d296788f6
COAST_URL=https://raw.githubusercontent.com/nvkelso/natural-earth-vector/a726d63745ff99cf26a03ae1c7cfb0d4f12fa517/geojson/ne_10m_coastline.geojson

inputs() {   # small inputs, checked before any expensive step
  mkdir -p raw/coast proc out
  need_sha data/usgs_comcat_snapshot_2026-12-13.csv "$CAT_SHA"
  cp data/usgs_comcat_snapshot_2026-12-13.csv raw/catalog.csv
  if [ -s data/ne_10m_coastline.geojson ]; then cp data/ne_10m_coastline.geojson raw/coast/ne_10m_coastline.geojson
  elif [ ! -s raw/coast/ne_10m_coastline.geojson ]; then curl -s -f -o raw/coast/ne_10m_coastline.geojson "$COAST_URL"; fi
  need_sha raw/coast/ne_10m_coastline.geojson "$COAST_SHA"
}

complete() {   # every station has StationXML and 15 day files, except the days known to be empty upstream
  local bad=0
  while read -r n s _; do
    [ -s "raw/$n.$s/resp.xml" ] || { echo "missing raw/$n.$s/resp.xml"; bad=1; }
    for d in $(seq -w 1 15); do
      [ -s "raw/$n.$s/2014-03-$d.mseed" ] && continue
      grep -qx "$n.$s 2014-03-$d" code/expected_missing_days.txt || { echo "missing $n.$s 2014-03-$d"; bad=1; }
    done
  done < code/stations.txt
  [ $bad = 0 ] || { echo "download incomplete; rerun code/download.sh"; exit 1; }
}

gate() { run gate.py; }   # the three frozen controls must pass before the target is scored

do_download() { bash code/download.sh | tee out/download.log; complete; }
do_process() {
  if [ "${REUSE:-0}" != 1 ] && { [ -n "$(ls -A proc 2>/dev/null)" ] || ls out/feat_*.npz >/dev/null 2>&1; }; then
    echo "proc/ or out/ already has outputs; use an empty tree or REUSE=1"; exit 1; fi
  complete
  while read -r n s _; do run preprocess.py "$n.$s"; run features.py "$n.$s"; done < code/stations.txt
}
do_frozen() {
  run search.py select
  run calib.py "$ROOT/raw/catalog.csv"
  run search.py null          # control 2
  run search.py posctrl       # control 3
  run search.py inject        # injection curve (~15 min on an idle machine)
  run search.py validate      # control 1
  gate
  run search.py target
  run search.py posctrl_java  # informational
  run physics.py
  run ponly.py                # single-band midpoints (exploratory)
}
do_post() {
  gate
  run search.py target
  run physics.py
  run posthoc_tmask.py landlegs
  run posthoc_export.py
  run posthoc_tmask.py run none     # frozen T set on the reduced injection grid (baseline)
  run posthoc_tmask.py run leg50
  run posthoc_tmask.py run island
  run posthoc_tail.py
  run taper_check.py
  run posthoc_casy2019.py           # v1.1.0: Anderson 2019 IU.CASY pick in the frozen search
  run posthoc_java.py               # v1.1.0: single-location post-hoc check, 2026 Java candidate
}

inputs
case "$STAGE" in
  download) do_download ;;
  process)  do_process ;;
  frozen)   do_frozen ;;
  post)     do_post ;;
  all)      do_download; do_process; do_frozen; do_post ;;
  *) echo "unknown stage $STAGE"; exit 1 ;;
esac
echo "run_all.sh $STAGE done"
