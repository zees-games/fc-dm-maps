#!/usr/bin/env python3
"""Fails when a world ignores its own map-tier texture rule (rules/<id>/textures.tsv).

Every row `source texture<TAB>free material` pins that source texture; a surface of worlds/<id>/<id>.json that uses the
source texture must draw the pinned material (`pbr:<material>` with or without the `pbr_` prefix), in the row's `r,g,b` tint
when it has a third column. A rule added or changed
without a regen, or a rule the converter did not honour, exits 1. Stdlib only.

Also honoured: an `a+b` pin on a blend (`free` and `free2`), a `devgrid` or `flat` pin drawn as its generated image,
`tools/toolsblack` drawn flat black, and a surface the material record makes a grate, glow or pane (`glass`). A leaf card
on a pinned texture is not: that is a banner or a sign drawn as foliage.

    tools/check_map_rules.py [id ...]
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rgb(text):
    """A third column as the converter takes it: `#rrggbb` or `r,g,b`."""
    if text.startswith("#"):
        return [int(text[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [float(v) for v in text.split(",")]


def pins(path, tints=None):
    out = {}
    for line in open(path, encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.rstrip("\n").split("\t")
        if len(cols) >= 2 and cols[1].strip():
            out[cols[0].strip().lower()] = cols[1].strip()
            if tints is not None and len(cols) > 2 and cols[2].strip():
                tints[cols[0].strip().lower()] = rgb(cols[2].strip())
    return out


def norm(free):
    return free.split(":", 1)[-1].removeprefix("pbr_")


DERIVED = ("fence", "grate", "bars", "ladder", "shield", "glow")    # plus glass*: the converter's see-through looks


def honoured(surface, pin):
    free = str(surface.get("free", ""))
    glass = str(surface.get("glass", ""))
    if glass.startswith("glass") or glass in DERIVED:
        return True
    if str(surface.get("material", "")).lower() == "tools/toolsblack" and free == "generated:flat:000000":
        return True
    first, _, second = pin.partition("+")
    if first in ("devgrid", "flat"):
        return free.startswith("generated:%s:" % first)
    if second and surface.get("free2") and norm(str(surface["free2"])) != norm(second):
        return False
    return norm(free) == norm(first)


def tinted(surface, tint):
    got = surface.get("tint") or [1, 1, 1]
    return str(surface.get("free", "")).startswith("generated:") or all(abs(a - b) < 0.02 for a, b in zip(got, tint))


def main(ids):
    bad = 0
    rules = os.path.join(ROOT, "rules")
    for mid in ids or sorted(os.listdir(rules)):
        tsv = os.path.join(rules, mid, "textures.tsv")
        world = os.path.join(ROOT, "worlds", mid, mid + ".json")
        if not os.path.isfile(tsv) or not os.path.isfile(world):
            continue
        tints = {}
        want = pins(tsv, tints)
        for m, free in sorted(want.items()):
            if norm(free).startswith("kenney_"):    # the texture gate counts a Kenney pick as devgrid (gs-map-convert PIN_ONLY): a pin must name a real material set
                print("%s: rules/%s/textures.tsv pins %s to a Kenney prototype set (devgrid)" % (mid, mid, m))
                bad += 1
        seen = {}
        for s in json.load(open(world, encoding="utf-8")).get("surfaces", []):
            m = str(s.get("material", "")).lower()
            if m in want and not honoured(s, want[m]):
                seen.setdefault((m, s.get("free")), 0)
                seen[(m, s.get("free"))] += 1
        for m, tint in sorted(tints.items()):    # the colour half of a pin: the right set untinted is still the wrong colour
            off = sum(1 for s in json.load(open(world, encoding="utf-8")).get("surfaces", [])
                      if str(s.get("material", "")).lower() == m and str(s.get("glass", "")) == "" and not tinted(s, tint))
            if off:
                print("%s: %s is not tinted %s on %d surface(s), rules/%s/textures.tsv" % (mid, m, ",".join("%g" % v for v in tint), off, mid))
                bad += 1
        for (m, free), n in sorted(seen.items()):
            print("%s: %s draws %s on %d surface(s), rules/%s/textures.tsv pins %s" % (mid, m, free, n, mid, want[m]))
            bad += 1
    print("check_map_rules: %s" % ("%d pin(s) not honoured" % bad if bad else "ok"))
    return 1 if bad else 0


sys.exit(main(sys.argv[1:]))
