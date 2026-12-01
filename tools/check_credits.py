#!/usr/bin/env python3
"""Fails when a map credit differs between maps.json and what ships (check_credits.py [PACKDIR ...]); the check is gs-map-convert's tools/check_credits.py.

gs-map-convert is a sibling checkout (`../gs-map-convert`, where gs-bootstrap clones it) or `$GS_MAP_CONVERT_PATH`.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for _p in (os.environ.get("GS_MAP_CONVERT_PATH", ""), os.path.join(ROOT, "..", "gs-map-convert")):
    if _p and os.path.isfile(os.path.join(_p, "tools", "check_credits.py")):
        sys.path.insert(0, os.path.join(_p, "tools"))
        break
else:
    sys.exit("check_credits: gs-map-convert (with tools/check_credits.py) was not found. Clone it beside this repository or set GS_MAP_CONVERT_PATH.")
import check_credits  # noqa: E402

sys.exit(check_credits.main(ROOT, sys.argv[1:]))
