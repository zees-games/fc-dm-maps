#!/usr/bin/env python3
"""Fails when a world draws a keyword stand-in (a flat Kenney model) where gs-map-convert has a library pick (check_wants_pick.py [ids...]).

gs-map-convert's `bsp.py standins --wants-pick` over worlds/<id>: "stale" when rules/models/picks.tsv already has a row the world was not regenerated
with, "unpicked" when the category table finds a library model nobody has picked yet. tools/wants_pick_known.json holds each world's
count at the last regen; a world over its count (an unlisted world counts as 0) exits 1, so the count may only shrink.
Needs the model library (`$GS_MODEL_LIBRARY`, else ~/art-library/models), so it runs from stage_packs.sh and by hand, not in CI.
gs-map-convert is a sibling checkout (`../gs-map-convert`) or `$GS_MAP_CONVERT_PATH`.
"""

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for _p in (os.environ.get("GS_MAP_CONVERT_PATH", ""), os.path.join(ROOT, "..", "gs-map-convert")):
    if _p and os.path.isfile(os.path.join(_p, "bsp.py")):
        break
else:
    sys.exit("check_wants_pick: gs-map-convert was not found. Clone it beside this repository or set GS_MAP_CONVERT_PATH.")
ids = sys.argv[1:] or sorted(d for d in os.listdir(os.path.join(ROOT, "worlds")) if os.path.isdir(os.path.join(ROOT, "worlds", d)))
cmd = [sys.executable, "-P", os.path.join(_p, "bsp.py"), "standins", "--wants-pick", "--known", os.path.join(ROOT, "tools", "wants_pick_known.json")]
sys.exit(subprocess.call(cmd + [os.path.join(ROOT, "worlds", i) for i in ids]))
