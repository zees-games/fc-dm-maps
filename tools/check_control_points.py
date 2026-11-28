#!/usr/bin/env python3
"""The control points of every map are valid, on a floor, reachable by both teams and start at the right end; the check is gs-map-convert's tools/check_control_points.py.

    tools/check_control_points.py                  every map (needs the converted maps in maps/ or --maps-dir)
    tools/check_control_points.py cp_station    these maps
    tools/check_control_points.py -v               list every problem

Failures not fixed yet are held by exact count in tools/control_points_known.json.
gs-map-convert is a sibling checkout (`../gs-map-convert`, where gs-bootstrap clones it) or `$GS_MAP_CONVERT_PATH`.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for _p in (os.environ.get("GS_MAP_CONVERT_PATH", ""), os.path.join(ROOT, "..", "gs-map-convert")):
    if _p and os.path.isfile(os.path.join(_p, "tools", "check_control_points.py")):
        sys.path.insert(0, os.path.join(_p, "tools"))
        break
else:
    sys.exit("check_control_points: gs-map-convert (with tools/check_control_points.py) was not found. Clone it beside this repository or set GS_MAP_CONVERT_PATH.")
import check_control_points  # noqa: E402

sys.exit(check_control_points.main(root=ROOT))
