#!/usr/bin/env python3
"""Register a converted map in maps.json, licence.json and the README tables (idempotent).

  python3 -P tools/register_map.py <id> <author> <gamebanana mod id> [--licence "CC BY-NC-ND 4.0"]

Modes come from zones/<id>.json. Run from the repository root.
"""
import argparse, json, os, re
NAMES = {"ffa": "free-for-all", "gungame": "gun game", "snipers": "snipers", "tdm": "team deathmatch", "ctf": "capture the flag", "cp": "control points"}
ap = argparse.ArgumentParser(); ap.add_argument("id"); ap.add_argument("author"); ap.add_argument("mod")
ap.add_argument("--licence", default="CC BY-NC-ND 4.0")
a = ap.parse_args()
page = "https://gamebanana.com/mods/" + a.mod
z = json.load(open("zones/%s.json" % a.id))
size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk("maps/" + a.id) for f in fs if "textures" not in r) if os.path.isdir("maps/" + a.id) else 0
m = json.load(open("maps.json"))
m["maps"] = [e for e in m["maps"] if e["id"] != a.id] + [{"id": a.id, "author": a.author, "source": page, "licence": "credited-community-map exception, textures and models replaced with free ones", "published": False, "modes": z["modes"], "bytes": size}]
json.dump(m, open("maps.json", "w"), indent=2); open("maps.json", "a").write("\n")
l = json.load(open("licence.json"))
l = [e for e in l if e["paths"] != ["maps/" + a.id]] + [{"paths": ["maps/" + a.id], "licence": a.licence.replace(" ", "-"), "exception": "credited-community-map", "title": a.id.replace("-", " ").title(), "author": a.author, "source_url": page, "removal_contact": "https://github.com/zees-games/fc-dm-maps/issues"}]
json.dump(l, open("licence.json", "w"), indent=2); open("licence.json", "a").write("\n")
r = open("README.md").read()
row = "| `%s` | %s |\n" % (a.id, ", ".join(NAMES[x] for x in z["modes"]))
r = re.sub(r"^\| `%s` \| [^|]*\|\n" % re.escape(a.id), "", r, flags=re.M)
r = r.replace("| every other map |", row + "| every other map |", 1)
crow = "| `%s` | %s | %s | %s |\n" % (a.id, a.author, page, a.licence)
r = re.sub(r"^\| `%s` \| [^\n]*\| %s \|\n" % (re.escape(a.id), re.escape(a.licence)), "", r, flags=re.M)
r = r.replace("\nIf you made one of these maps", crow.join(["", ""]).rstrip("\n") + "\n\nIf you made one of these maps", 1) if False else r.replace("\n\nIf you made one of these maps", "\n" + crow.rstrip("\n") + "\n\nIf you made one of these maps", 1)
open("README.md", "w").write(r)
print("registered", a.id, z["modes"])
