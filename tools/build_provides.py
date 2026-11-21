#!/usr/bin/env python3
"""Writes maps/<id>/provides.json, one per map pack, the Workshop listing; the logic is gs-map-convert's tools/build_provides.py.

    tools/build_provides.py            # rewrite
    tools/build_provides.py --check    # exit 1 if stale or an entry is bad

gs-map-convert is a sibling checkout (`../gs-map-convert`, where gs-bootstrap clones it) or `$GS_MAP_CONVERT_PATH`.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = ["gamemann/game-fatal-contact"]  # the prod game id; game-fatal-contact is its retired name
# The Workshop page every map pack joins as a member (the site never gives one map a page of its own).
COLLECTION = "fc-dm-maps"
SKIP = set()  # maps no accepted map_kind describes


def map_kind(mid):
    return "arena"


for _p in (os.environ.get("GS_MAP_CONVERT_PATH", ""), os.path.join(ROOT, "..", "gs-map-convert")):
    if _p and os.path.isfile(os.path.join(_p, "tools", "build_provides.py")):
        sys.path.insert(0, os.path.join(_p, "tools"))
        break
else:
    sys.exit("build_provides: gs-map-convert was not found. Clone it beside this repository or set GS_MAP_CONVERT_PATH.")
import build_provides  # noqa: E402

sys.exit(build_provides.run(ROOT, GAMES, pack="each", skip=SKIP, map_kind=map_kind, collection=COLLECTION))
