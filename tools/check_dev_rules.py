#!/usr/bin/env python3
"""Fails when a map-tier texture rule draws a dev/ measurement texture as anything but the grid (owner 2026-12-22).

A rules/<id>/textures.tsv row for such a texture must name `devgrid`; the one exception is a wooden prop (the texture's
name says wood) pinned to a wood set. Which textures count is gs-map-convert's `licence.dev_grid`.

    tools/check_dev_rules.py
"""

import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for _p in (os.environ.get("GS_MAP_CONVERT_PATH", ""), os.path.join(ROOT, "..", "gs-map-convert")):
    if _p and os.path.isfile(os.path.join(_p, "gsbsp", "licence.py")):
        sys.path.insert(0, _p)
        break
else:
    sys.exit("check_dev_rules: gs-map-convert was not found. Clone it beside this repository or set GS_MAP_CONVERT_PATH.")
from gsbsp import licence  # noqa: E402

bad = 0
for path in sorted(glob.glob(os.path.join(ROOT, "rules", "*", "textures.tsv"))):
    with open(path, encoding="utf-8") as f:
        for line in f:
            cols = [c.strip() for c in line.rstrip("\n").split("\t")]
            if line.startswith("#") or len(cols) < 2 or not cols[1] or cols[1] == licence.DEV_GRID or not licence.dev_grid(cols[0]):
                continue
            if "wood" in cols[0].lower().rsplit("/", 1)[-1] and any(w in cols[1] for w in ("Wood", "wood", "Plank", "plank")):
                continue
            print("%s: %s pins %s; a dev/ texture keeps the grid (remove the row)" % (os.path.relpath(path, ROOT), cols[0], cols[1]))
            bad += 1
print("check_dev_rules: %s" % ("%d row(s)" % bad if bad else "ok"))
sys.exit(1 if bad else 0)
