#!/usr/bin/env python3
"""Control point maps list the `cp` mode and their `control_points` follow docs/control-points.md (game-fatal-contact).

    tools/check_cp_manifests.py            every map
    tools/check_cp_manifests.py cp-station these maps

A map is a control point map when its world manifest keeps at least two points: `team_control_point` or
`dod_control_point` entities, or `trigger_capture_area` / `dod_capture_area` areas. A map with one is a
single-point or flag map and cannot host the line.
Fails when such a map's zone does not list `cp` (the vote would never offer the mode), when a zone lists `cp`
for a map with no such entity, and when a manifest's `control_points` break the schema: at least two points,
each an `origin` of three numbers, unique `id` and `index`, an `owner` of "", red or blue, a positive `radius`
and `capture_seconds`, red's owner at the lowest order and blue's at the highest.
A single-point map's manifest is not held to that schema. A manifest with no `control_points` yet is counted, not failed: the mode then runs on its three-point fallback
until the map is re-converted with a converter that writes the points.
The shared floor/reachability checker is tools/check_control_points.py.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKERS = ("team_control_point", "dod_control_point", "trigger_capture_area", "dod_capture_area")


def load(path):
    with open(path) as f:
        return json.load(f)


def schema_errors(points):
    errs = []
    if not isinstance(points, list) or len(points) < 2:
        return ["fewer than two control points"]
    ids, idx = set(), set()
    for n, p in enumerate(points, 1):
        index = p.get("index", n)
        pid = p.get("id", "cp%s" % index)
        o = p.get("origin")
        if not (isinstance(o, list) and len(o) == 3 and all(isinstance(v, (int, float)) for v in o)):
            errs.append("%s: origin is not three numbers" % pid)
        if p.get("owner", "") not in ("", "red", "blue"):
            errs.append("%s: owner %r is not '', red or blue" % (pid, p.get("owner")))
        for key in ("radius", "capture_seconds"):
            if key in p and not (isinstance(p[key], (int, float)) and p[key] > 0):
                errs.append("%s: %s must be a positive number" % (pid, key))
        if pid in ids:
            errs.append("%s: duplicate id" % pid)
        if index in idx:
            errs.append("%s: duplicate index %s" % (pid, index))
        ids.add(pid)
        idx.add(index)
    line = sorted(points, key=lambda p: p.get("order", p.get("index", 0)))
    if line[0].get("owner", "") == "blue" or line[-1].get("owner", "") == "red":
        errs.append("the line must run from red's end to blue's (lowest order red, highest blue)")
    return errs


def main(argv):
    names = argv or sorted(d for d in os.listdir(os.path.join(ROOT, "zones")) if d.endswith(".json"))
    ids = [i[:-5] if i.endswith(".json") else i for i in names]
    failed, without, checked = [], 0, 0
    for mid in ids:
        zpath = os.path.join(ROOT, "zones", mid + ".json")
        wpath = os.path.join(ROOT, "worlds", mid, mid + ".json")
        if not (os.path.isfile(zpath) and os.path.isfile(wpath)):
            continue
        zone, man = load(zpath), load(wpath)
        is_cp = max(sum(1 for e in man.get("entities", []) if e.get("classname") == c) for c in MARKERS) >= 2
        lists = "cp" in zone.get("modes", [])
        checked += 1
        problems = []
        if is_cp and not lists:
            problems.append("has control points but zones/%s.json does not list cp" % mid)
        if lists and not is_cp:
            problems.append("zones/%s.json lists cp but the map has fewer than two capture areas" % mid)
        pts = man.get("control_points")
        # A single-point map (one capture area, no cp mode) keeps its lone point as data; the line schema is for maps that host the line.
        if pts is not None and (lists or is_cp):
            problems += schema_errors(pts)
        elif lists:
            without += 1
        for p in problems:
            print("FAIL %s: %s" % (mid, p))
        if problems:
            failed.append(mid)
    print("check_cp_manifests: %d maps, %d failed, %d list cp with no control_points in the manifest yet (three-point fallback)" % (checked, len(failed), without))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
