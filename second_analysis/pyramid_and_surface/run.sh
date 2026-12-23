#!/bin/bash
# As supplied, without the steps for a part that is outside the scope of the paper.
set -eu
cd "$(dirname "$0")"
grep -v SHIP.md lock | sha256sum -c -
export OPENBLAS_NUM_THREADS=1
python stepped.py
python sim.py
python sim.py stepped
python measure.py
python control.py
python maps.py
python report.py
python crop.py
