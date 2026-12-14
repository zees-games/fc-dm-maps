#!/usr/bin/env python3
"""Fails when a world draws a prop nothing holds up or at the wrong size (check_props.py [ids...]): gs-map-convert's `bsp.py propaudit --strict --require-support` over worlds/<id>.

--require-support makes a missing or stale .bin a failure, not a skipped check: a world whose bin does not match its manifest (fetch_worlds.sh, or regen_worlds.sh) was never audited before.
Needs the .bin files (not in git), so it runs from stage_packs.sh and by hand, not in CI.
gs-map-convert is a sibling checkout (`../gs-map-convert`) or `$GS_MAP_CONVERT_PATH`.
"""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for _p in (os.environ.get("GS_MAP_CONVERT_PATH", ""), os.path.join(ROOT, "..", "gs-map-convert")):
    if _p and os.path.isfile(os.path.join(_p, "bsp.py")):
        break
else:
    sys.exit("check_props: gs-map-convert was not found. Clone it beside this repository or set GS_MAP_CONVERT_PATH.")
ids = sys.argv[1:] or sorted(d for d in os.listdir(os.path.join(ROOT, "worlds")) if os.path.isdir(os.path.join(ROOT, "worlds", d)))
# a held map (tools/props_known.json) may keep its bounds_off count and nothing else: lifted and floating stay at zero
with open(os.path.join(ROOT, "tools", "props_known.json"), encoding="utf-8") as f:
    known = {k: v for k, v in json.load(f).items() if not k.startswith("_")}
base = [sys.executable, "-P", os.path.join(_p, "bsp.py"), "propaudit", "--support", "--require-support", "--top", "0"]
rc = 0
strict = [os.path.join(ROOT, "worlds", i) for i in ids if i not in known]
if strict:
    rc |= subprocess.call(base + ["--strict"] + strict)
for i in ids:
    if i in known:
        rc |= subprocess.call(base + ["--strict", "--max-bounds-off", str(known[i]), os.path.join(ROOT, "worlds", i)])
sys.exit(1 if rc else 0)
