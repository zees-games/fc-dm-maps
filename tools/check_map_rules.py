#!/usr/bin/env python3
"""Fails when a world ignores its own map-tier texture rule (rules/<id>/textures.tsv).

Every row `source texture<TAB>free material` pins that source texture; a surface of worlds/<id>/<id>.json that uses the
source texture must draw the pinned material (`pbr:<material>` with or without the `pbr_` prefix). A rule added or changed
without a regen, or a rule the converter did not honour, exits 1. Stdlib only.

    tools/check_map_rules.py [id ...]
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pins(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.rstrip("\n").split("\t")
        if len(cols) >= 2 and cols[1].strip():
            out[cols[0].strip().lower()] = cols[1].strip()
    return out


def norm(free):
    return free.split(":", 1)[-1].removeprefix("pbr_")


def honoured(drawn, pin):
    if pin == "devgrid":    # the converter's own grid is drawn as generated:devgrid:<the original's colour>
        return drawn.startswith("generated:devgrid")
    return norm(drawn) == norm(pin)


def main(ids):
    bad = 0
    rules = os.path.join(ROOT, "rules")
    for mid in ids or sorted(os.listdir(rules)):
        tsv = os.path.join(rules, mid, "textures.tsv")
        world = os.path.join(ROOT, "worlds", mid, mid + ".json")
        if not os.path.isfile(tsv) or not os.path.isfile(world):
            continue
        want = pins(tsv)
        for m, free in sorted(want.items()):
            if norm(free).startswith("kenney_"):    # the texture gate counts a Kenney pick as devgrid (gs-map-convert PIN_ONLY): a pin must name a real material set
                print("%s: rules/%s/textures.tsv pins %s to a Kenney prototype set (devgrid)" % (mid, mid, m))
                bad += 1
        seen = {}
        for s in json.load(open(world, encoding="utf-8")).get("surfaces", []):
            m = str(s.get("material", "")).lower()
            if m in want and not honoured(str(s.get("free", "")), want[m]):
                seen.setdefault((m, s.get("free")), 0)
                seen[(m, s.get("free"))] += 1
        for (m, free), n in sorted(seen.items()):
            print("%s: %s draws %s on %d surface(s), rules/%s/textures.tsv pins %s" % (mid, m, free, n, mid, want[m]))
            bad += 1
    print("check_map_rules: %s" % ("%d pin(s) not honoured" % bad if bad else "ok"))
    return 1 if bad else 0


sys.exit(main(sys.argv[1:]))
