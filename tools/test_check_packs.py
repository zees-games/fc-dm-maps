#!/usr/bin/env python3
"""Tests of stage_packs.sh never copying a source-decoded texture (the gate itself is tested in gs-map-convert) and of pack_licence.py.

    python3 tools/test_check_packs.py        # stdlib only; runs in CI (.github/workflows/check.yml)
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pack_licence  # noqa: E402

COVERAGE = {"lists": {"textures_unmapped": ["CS_ITALY/ORANGE", "COLOR/GOLDEN YELLOW"], "textures_flat": ["mustafar/blackbarrel"]},
            "textures": {"nearest_photo": ["props/cardboardbox001a"]}}


def put(path, data=b"x"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data if isinstance(data, bytes) else data.encode())


def make_pack(root, pid="m1"):
    for rel in ("%s.json", "%s.bin", "%s_lightmap.png"):
        put(os.path.join(root, rel % pid))
    put(os.path.join(root, "provides.json"), "{}")
    put(os.path.join(root, "licence.json"), "{}")
    put(os.path.join(root, "worlds", pid, pid + ".json"), "{}")
    put(os.path.join(root, "worlds", pid, pid + ".coverage.json"), json.dumps(COVERAGE))
    put(os.path.join(root, "worlds", pid, "textures", "fb_Concrete044D.webp"))
    put(os.path.join(root, "worlds", pid, "textures", "gen_flat.png"))
    put(os.path.join(root, "worlds", pid, "models", "polyhaven", "clock", "textures", "cs_italy_orange.jpg"))  # library name, not a source map


class StagePacks(unittest.TestCase):
    """stage_packs.sh against a fake repository and a stub converter: the source-decoded textures/ never reach the pack."""

    def test_stage_drops_textures_and_gate_passes(self):
        gate = os.environ.get("GS_MAP_CONVERT_PATH") or os.path.join(HERE, "..", "..", "gs-map-convert")
        if not os.path.isfile(os.path.join(gate, "tools", "check_packs.py")):
            self.skipTest("gs-map-convert is not beside this repository (GS_MAP_CONVERT_PATH)")
        tmp = tempfile.mkdtemp()
        try:
            repo = os.path.join(tmp, "repo")
            os.makedirs(os.path.join(repo, "tools"))
            shutil.copy(os.path.join(HERE, "stage_packs.sh"), os.path.join(repo, "tools"))
            shutil.copy(os.path.join(HERE, "check_packs.py"), os.path.join(repo, "tools"))
            shutil.copy(os.path.join(HERE, "pack_licence.py"), os.path.join(repo, "tools"))
            shutil.copy(os.path.join(HERE, "check_credits.py"), os.path.join(repo, "tools"))
            for rel in ("m1.json", "m1.bin", "m1_lightmap.png", "provides.json"):
                put(os.path.join(repo, "maps", "m1", rel))
            put(os.path.join(repo, "maps", "m1", "licence.json"), json.dumps([{"paths": ["m1"], "licence": "none stated"}]))
            put(os.path.join(repo, "licence.json"), json.dumps([{"paths": ["maps/m1"], "licence": "CC-BY-NC-ND-4.0"}]))
            put(os.path.join(repo, "maps", "m1", "textures", "cs_italy_orange.png"))
            put(os.path.join(repo, "maps", "m1", "textures", "sky_up.png.import"))
            put(os.path.join(repo, "worlds", "m1", "m1.json"), "{}")
            put(os.path.join(repo, "worlds", "m1", "m1.coverage.json"), json.dumps(COVERAGE))
            put(os.path.join(repo, "worlds", "m1", "textures", "fb_Grass004.webp"))
            put(os.path.join(repo, "worlds", "m1", "textures", "fb_Grass004.webp.import"))
            put(os.path.join(repo, "maps", "m1", "m1_lightmap.png.import"))
            conv = os.path.join(tmp, "convert")  # stub of gs-map-convert: `bsp.py bundle WORLD --out OUT --strict` copies the folder
            put(os.path.join(repo, "tools", "check_props.py"), "pass\n")  # stage_packs.sh runs the prop audit, which needs real baked .bin worlds
            put(os.path.join(repo, "tools", "check_wants_pick.py"), "pass\n")  # and the wants-pick ratchet, which needs the model library
            put(os.path.join(conv, "bsp.py"),
                "import shutil, sys, os\nw = sys.argv[2]\nout = sys.argv[sys.argv.index('--out') + 1]\n"
                "shutil.copytree(w, os.path.join(out, os.path.basename(w)))\n")
            put(os.path.join(conv, "tools", "models", "texture_flat.py"), "pass\n")  # stage_packs.sh also runs the converter's texture_flat.py on the pack copy
            out = os.path.join(tmp, "out")
            env = dict(os.environ, GS_MAP_CONVERT=conv, GS_MAP_CONVERT_PATH=gate, GS_PY=sys.executable)
            r = subprocess.run(["bash", os.path.join(repo, "tools", "stage_packs.sh"), out, "m1"], env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertFalse(os.path.exists(os.path.join(out, "m1", "textures")))
            self.assertTrue(os.path.isfile(os.path.join(out, "m1", "m1.bin")))
            self.assertFalse(os.path.exists(os.path.join(out, "m1", "m1_lightmap.png.import")))
            self.assertFalse(os.path.exists(os.path.join(out, "m1", "worlds", "m1", "textures", "fb_Grass004.webp.import")))
            self.assertTrue(os.path.isfile(os.path.join(out, "m1", "worlds", "m1", "textures", "fb_Grass004.webp")))
            with open(os.path.join(out, "m1", "licence.json")) as f:
                self.assertEqual(json.load(f)[0]["licence"], "CC-BY-NC-ND-4.0")
        finally:
            shutil.rmtree(tmp)


class PackLicence(unittest.TestCase):
    ROOT = {"paths": [""], "licence": "MIT", "author": "TMC"}
    REPO = [{"paths": ["maps/m1"], "licence": "CC-BY-NC-ND-4.0", "exception": "credited-community-map", "title": "M1", "author": "A", "source_url": "https://x/y"}]

    def test_none_stated_is_replaced(self):
        pack = [self.ROOT, {"paths": ["m1", "textures/"], "licence": "none stated", "author": "unknown", "removal_contact": "r"}]
        out, found = pack_licence.merge(pack, self.REPO, "m1")
        self.assertTrue(found)
        self.assertEqual(out[0], self.ROOT)
        self.assertEqual((out[1]["licence"], out[1]["author"], out[1]["removal_contact"]), ("CC-BY-NC-ND-4.0", "A", "r"))

    def test_missing_entry_is_added_and_unknown_map_untouched(self):
        out, found = pack_licence.merge([self.ROOT], self.REPO, "m1")
        self.assertEqual((found, len(out), out[1]["paths"][0]), (True, 2, "m1"))
        self.assertEqual(pack_licence.merge([self.ROOT], self.REPO, "zz"), ([self.ROOT], False))


if __name__ == "__main__":
    unittest.main(verbosity=1)
