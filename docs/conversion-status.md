# GameBanana conversion status

Generated from `zones/`, `worlds/` and `licence.json` by the batch conversion (branch `maps-cp-1`). Counts are what the converter recorded; Screenshots use dot-map `tools/screenshot.sh --view=overview`: 6 of 30 (2skyscraper, artpass-ym, balloon-race, beach-invasion, box-killer, corporation-b3) were rendered and look sane; the other 24 are not reviewed yet.

| Map | GameBanana | Author | Modes | Movers | Gameplay not as the original |
|---|---|---|---|---|---|
| cp-2skyscraper | [69226](https://gamebanana.com/mods/69226) | Termaximus | ffa, tdm, gungame, cp, ctf | 38 | 18 |
| cp-artpass-ym | [69135](https://gamebanana.com/mods/69135) | Youme | ffa, tdm, gungame, cp, ctf | 10 | 19 |
| cp-balloon-race | [69142](https://gamebanana.com/mods/69142) | Chuckstar | ffa, tdm, gungame, cp | 37 | 34 |
| cp-beach-invasion | [69294](https://gamebanana.com/mods/69294) | Boneyard | ffa, tdm, gungame, cp | 9 | 16 |
| cp-box-killer | [69325](https://gamebanana.com/mods/69325) | ts2do | ffa, tdm, gungame, cp, ctf | 0 | 12 |
| cp-corporation-b3 | [69410](https://gamebanana.com/mods/69410) | TheHawk | ffa, tdm, gungame, cp, ctf | 22 | 21 |
| cp-degrootkeep-v2 | [69446](https://gamebanana.com/mods/69446) | JBEZORG | ffa, tdm, gungame, cp, ctf | 3 | 20 |
| cp-frantic-factory | [69556](https://gamebanana.com/mods/69556) | DevBat | ffa, tdm, gungame, cp, ctf | 47 | 27 |
| cp-gallery-b1 | [69570](https://gamebanana.com/mods/69570) | Brainsample | ffa, tdm, gungame, cp, ctf | 38 | 21 |
| cp-glacier-rc6 | [69577](https://gamebanana.com/mods/69577) | Acegikmo | ffa, tdm, gungame, cp, ctf | 9 | 24 |
| cp-gold-rush | [70272](https://gamebanana.com/mods/70272) | Tehk | ffa, tdm, gungame, cp | 34 | not recounted |
| cp-lost | [69720](https://gamebanana.com/mods/69720) | delrio | ffa, tdm, gungame, cp | 4 | 15 |
| cp-orange-final | [69835](https://gamebanana.com/mods/69835) | temion | ffa, tdm, gungame, cp, ctf | 0 | 13 |
| cp-orange-horizon | [69843](https://gamebanana.com/mods/69843) | Ztride | ffa, tdm, gungame, cp | 2 | 66 |
| cp-orange-superfort-tbr | [69864](https://gamebanana.com/mods/69864) | OranjeHazelnoot | ffa, tdm, gungame, cp, ctf | 4 | 18 |
| cp-orange-vertical | [69879](https://gamebanana.com/mods/69879) | Ztride | ffa, tdm, gungame, cp | 2 | 21 |
| cp-orange-z7 | [69907](https://gamebanana.com/mods/69907) | xDarkBirdx | ffa, tdm, gungame, cp, ctf | 71 | 22 |
| cp-overflow-v4 | [69921](https://gamebanana.com/mods/69921) | Predulus | ffa, tdm, gungame, cp, ctf | 18 | 21 |
| cp-process | [69953](https://gamebanana.com/mods/69953) | Deadman | ffa, tdm, gungame, cp, ctf | 22 | 18 |
| cp-redfort-b3 | [69979](https://gamebanana.com/mods/69979) | mrmof | ffa, tdm, gungame, cp | 15 | 21 |
| cp-science2 | [70027](https://gamebanana.com/mods/70027) | Shmitz | ffa, tdm, gungame, cp | 26 | 30 |
| cp-shock | [69195](https://gamebanana.com/mods/69195) | Snipergen | ffa, tdm, gungame, cp, ctf | 6 | 12 |
| cp-station | [70085](https://gamebanana.com/mods/70085) | Youme | ffa, tdm, gungame, cp, ctf | 64 | 26 |
| cp-towerbridge | [70130](https://gamebanana.com/mods/70130) | dertend2000 | ffa, tdm, gungame, ctf | 24 | 17 |
| cp-toystore | [70353](https://gamebanana.com/mods/70353) | Kev_Boy | ffa, tdm, gungame, cp | 4 | 24 |
| cp-train | [69230](https://gamebanana.com/mods/69230) | UndeadSpectre | ffa, tdm, gungame, cp, ctf | 20 | 36 |
| cp-treehouse | [70154](https://gamebanana.com/mods/70154) | Gonfin | ffa, tdm, gungame, cp, ctf | 22 | 23 |
| cp-warpath2 | [70200](https://gamebanana.com/mods/70200) | sacrifist | ffa, tdm, gungame, cp, ctf | 10 | 19 |
| cp-whitebase-v1 | [70213](https://gamebanana.com/mods/70213) | dertend2000 | ffa, tdm, gungame, cp | 48 | 26 |
| cp-wolf | [70223](https://gamebanana.com/mods/70223) | ts2do | ffa, tdm, gungame, cp, ctf | 10 | 14 |

Movers are tracktrains, doors, movelinear, rotating doors and conveyors the runtime animates. `tools/check_movers.gd` runs a stored world headless and reports which of them change pose after their start input (cp-train 18 of 18, cp-balloon-race 36 of 37; the one that stays is a locked rotating door, `chest_01_door`).

Known gaps: `logic_timer` entities with `RefireTime 0` (cp-train has some) flood the event queue at tick 0 in the dot-map runtime; Source fires them once per think, so the runtime needs a minimum interval of one tick.

## Capture the flag maps (branch `maps-ctf-1`)

Same pipeline (`gs-map-convert/tools/gb_batch.py`: fetch, convert, orig, readme). Flags come from the BSP's `item_teamflag` entities. "Look" is the visual check of a screenshot on a GPU box; rows marked "not viewed yet" are still to be looked at.

| Map id | GameBanana | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `ctf-bball2` | 70551 | ffa gungame snipers tdm ctf | 9 | ok: sand court, backboards visible | |
| `ctf-magnetic` | 70829 | ffa gungame snipers tdm ctf | 12 | ok; black wall-panel gaps, box stand-ins for 12 models | |
| `ctf-well2` | 71135 | ffa gungame snipers tdm ctf | 12 | ok: textured multi-level interior | 16 models unmapped (boxes) |
| `ctf-pirate-ship` | 70899 | ffa gungame snipers tdm ctf | 16 | ok: two ships on water | 10 textures unmapped |
| `ctf-aerospace-b4` | 70511 | ffa gungame snipers tdm ctf | 11 | ok interior; overview camera sits in fog shell | 27 models unmapped; red 16 / blue 12 spawns |
| `ctf-powerhouse-final` | 70907 | ffa gungame snipers tdm ctf | 13 | ok interior; overview shows unlit grey shell | |
| `ctf-hall-of-death` | 70768 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-royal-b3` | 70961 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-bank-job` | 70536 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-dark-tower` | 70396 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-skating-rink` | 71051 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-barn` | 70539 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-operative` | 70871 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-atrophy` | 70400 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-100-yards` | 70448 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-freezers-v2` | 70737 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-installation-v2` | 70794 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-canyon-final` | 70596 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |
| `ctf-cruise-b3a` | 70649 | ffa gungame tdm ctf | not counted | not viewed yet | 2 flags from the BSP |

### Not converted

| Map | Reason |
| --- | --- |
| Convoy v2 (70635) | the BSP's entity lump is all zero bytes: no spawns, no flags, nothing to play; ask the author for an unprotected build |
| Outset (70883) | the BSP carries no `classname` in its entity lump: no spawns; same |

## Day of Defeat: Source maps (branch `maps-dod-1`)

Same pipeline (`gs-map-convert/tools/gb_batch.py`: fetch, convert, orig, readme). Capture points come from `dod_control_point` / `dod_capture_area`, mapped to the `control_points` schema (default owner 1 = Allies = blue, 2 = Axis = red; spawns from `info_player_allies` / `info_player_axis`). 19 of 25 ids converted. Modes: ffa tdm gungame, control points. Not done: moving props (mover runtime), GPU look pass, full `./game.sh test`.

Converted: adanti, caen-b07, cherbourg, churchyard, coire-rc3, dijon, goodwood, harrington, kolsch, lennon, marseilles, pacific-b1, salerno, snowbridge-explode, strand, sturm, stuttgart, vigilance, wn71.

Known spawn failures (`tools/spawns_known.json`): harrington 29 and kolsch 16 spawns sit more than 96 units above the probed floor (raised walkways).

Id 64811: the owner list gave it for both Harrionton and Vigilance. It is `dod_vigilance`; Harrington is `dod_harrington` (64215, used; 64216 and 64217 are alternates).

### Not converted

| GameBanana | Map | Reason |
| --- | --- | --- |
| 63848 | Anvil | entity lump zeroed in the BSP: no spawns or points |
| 64229 | Hill Classic | entity lump zeroed |
| 64783 | Tunisia | entity lump zeroed |
| 64136 | Farmers | entity lump zeroed |
| 64057 | Daybreak | entity lump zeroed |
| 64382 | Omaha v2 | no BSP in the archive |

## Review (all 30 rendered on a GPU box)

Each map was rendered at `--view=overview` and `--view=spawn` (gs-map `tools/screenshot.sh` through `gpu.sh`) and the images were looked at. Verdict for every map: **textured, lit, geometry present, no black or untextured surfaces, no unmapped model**; the coverage reports list 0 unmapped textures and models. The orange maps (`cp-orange-*`), `cp-train` (dust haze) and `cp-wolf` are dark or tinted by their own lighting, not by missing textures. Only spawn views were checked for spawns in walls and team sides; control-point reachability and per-team side were not walked through, so they stay unverified.

**cp-gold-rush was empty in the first batch** (0 surfaces): `bsp.py regen arena/cp-gold-rush` resolved to an earlier corrupt same-size extraction in the lossless store. `regen_worlds.sh` and `make_orig.sh` now regen by the sha256 prefix of the file, and gold-rush has 2154 surfaces, 146 models, 34 movers.

## Movers

- `logic_timer` with `RefireTime 0` (cp-train has some) used to flood tick 0; gs-map's `GSMapTimer` now never refires inside the tick it fired in (gs-map 27ba638, with an `io_demo` check).
- `tools/check_driven.gd` loads a stored world headless and advances time with no inputs: cp-train 14 of 14 tracktrains move on their own (the 4 still ones are spawn doors); cp-balloon-race 12 of 37 (both balloons, both sharks and the flags); the rest are doors, arrows and pointers that wait for a trigger.
- `chest_01_door` (cp-balloon-race, `func_door_rotating`) is opened by a `logic_relay`; sent `Unlock` then `Open` it swings (`--send=chest_01_door:Unlock --send=chest_01_door:Open`). It was not broken, it only waits for its relay.
- surf-logic-audit-1 (origin) has no global mover-collision change that main lacks (its commits are I/O coverage and toggled brushes), so nothing was pulled.

## Internal `_orig` packs

`tools/make_orig.sh` writes the full-replica packs (original textures and models) to `~/projects/mapsrc/orig/<id>_orig/` for all 30 batch maps. They are never published. `cp-orange-x3` (an older map, not in the batch) has none.

Known gaps: a real client fetching a delivered CP pack over the wire is not covered by a suite (see game-fatal-contact `docs/imported-maps.md`, Delivered maps: the catalogue adopts a pack without fetching it and `FcMapSession._mount_delivered` fetches on the change).

## Control point checker

`tools/check_control_points.py` (launcher for the shared gs-map-convert checker) validates schema, floor, radius, reachability from both teams' spawns, and that blue starts at the low orders. `tools/control_points_known.json` is the ratchet (28 maps, simulated from the pre-fix manifests); regenerate the maps with the new converter (radius clamp, orient_points) and shrink it. DoD visual defects (adanti spawn void, tunisia darkness, stand-in props) are not fixed yet: no godot binary on this box to render.
