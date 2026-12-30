<p align="right"><a href="../README.md">← Back to README</a></p>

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
| `ctf-magnetic` | 70829 | ffa gungame snipers tdm ctf | 12 | 2026-11-28: black wall-panel gaps were metal/ibeam001/002 mapped to the alpha grate; remapped to steel plate (rules/pbr/textures.tsv), re-render queued. Black sky is authored (toolsblack). Box stand-ins for 12 models remain | |
| `ctf-well2` | 71135 | ffa gungame snipers tdm ctf | 12 | 2026-11-28: ok, re-viewed: textured multi-level interior, sky and glass fine | 16 models unmapped (boxes) |
| `ctf-pirate-ship` | 70899 | ffa gungame snipers tdm ctf | 16 | ok: two ships on water | 10 textures unmapped |
| `ctf-aerospace-b4` | 70511 | ffa gungame snipers tdm ctf | 11 | 2026-11-28: ok interior; overview grey is the map's own fog (end 64 m) seen from the far overview camera, not a missing shell | 27 models unmapped; red 16 / blue 12 spawns |
| `ctf-powerhouse-final` | 70907 | ffa gungame snipers tdm ctf | 13 | 2026-11-28: ok interior; overview grey is the map's own fog (start 40, end 65 m) from the far camera, not an unlit shell; only 3 sky3d surfaces, all textured | |
| `ctf-hall-of-death` | 70768 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured interior, windows and carpet fine (overview small, no sky shell issue) | 2 flags from the BSP |
| `ctf-royal-b3` | 70961 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured timber hall, dark but lit; red patch in one spawn view is a team marker prop | 2 flags from the BSP |
| `ctf-bank-job` | 70536 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured offices, carpet, ceiling tiles, props | 2 flags from the BSP |
| `ctf-dark-tower` | 70396 | ffa gungame tdm ctf | not counted | 2026-11-28: dark by design: the map's own black/white dev materials (`blacknwhite/black` is a flat black, night sky); outlines and windows read, nothing missing | 2 flags from the BSP |
| `ctf-skating-rink` | 71051 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured tiles, walls, banners; teal floor glow is lightmap colour | 2 flags from the BSP |
| `ctf-barn` | 70539 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: overview and spawn views textured | 2 flags from the BSP |
| `ctf-operative` | 70871 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured, bright lightmapped interior (overexposed but nothing untextured) | 2 flags from the BSP |
| `ctf-atrophy` | 70400 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured desert base and interior, sky fine | 2 flags from the BSP |
| `ctf-100-yards` | 70448 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured; main hall floor renders near black (dim lightmap under the skylight), not a missing texture | 2 flags from the BSP |
| `ctf-freezers-v2` | 70737 | ffa gungame tdm ctf | not counted | 2026-11-28: ok in spawn views (brick, plaster, stone floor textured); overview re-shot 2026-11-28 (llvmpipe, fog off): whole map textured, no defect | 2 flags from the BSP |
| `ctf-installation-v2` | 70794 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured desert base, rusty walls and floors, sky fine | 2 flags from the BSP |
| `ctf-canyon-final` | 70596 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: textured concrete rooms, tiles and ceilings (overview re-shot 2026-11-28 on llvmpipe: textured, no defect) | 2 flags from the BSP |
| `ctf-cruise-b3a` | 70649 | ffa gungame tdm ctf | not counted | 2026-11-28: ok: overview plus 8 of the 32 spawns shot 2026-11-28 (hold and upper deck rooms): textured steel, deck tiles, lit portholes, no black or untextured faces (banner props are stand-in colour) | 2 flags from the BSP |

### Re-fetched with unar

Convoy v2 and Outset were first recorded as unconvertible (zeroed entity lump). That was an extraction bug: bsdtar and 7z write zero-filled files for old RAR methods; `unar` extracts them whole (`gb_batch.py` tries it first). Convoy (70634, the first version) came from the same archive family and is added too.

| Map id | GameBanana | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `ctf-convoy-v2` | 70635 | ffa gungame tdm ctf | 13 | not viewed yet | 2 flags from the BSP |
| `ctf-outset` | 70883 | ffa gungame tdm ctf | 8 | not viewed yet | 2 flags from the BSP |
| `ctf-convoy` | 70634 | ffa gungame tdm ctf | 13 | not viewed yet | 2 flags from the BSP; first version of Convoy |

## Deathmatch / GunGame maps (branch `maps-dm-1`)

27 of 38 judged from contact sheets (face at spawn, far, mid, overview). Not viewed yet: chupong-mountain, mendrion, radiactivno, tension, texture-crazy-run, tropic-wars, tunnel-rats, warehouse-atx, ware, whitehouse, wild-west. Spawn yaws were turned toward open space with gs-map-convert `tools/face_world_spawns.py` (24 of 38 worlds changed). The tool now counts solid props as walls; dawnville and wild-west were re-faced with it, the other worlds not yet.

| Map id | GameBanana id | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `3houses` | 117132 | ffa gungame tdm | 3 | judged 2026-11-28 | no flags or capture points in the BSP; blue cast from sky ambient (authentic); trees/ferns/crates are flat stand-ins; ambient chroma limit 1.2 (rules/<id>/environment.json) |
| `operation-925` | 117899 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; dark blue cast, flat stand-ins |
| `hangumhigh` | 117405 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; blue cast, flat stand-in props |
| `tropic-wars` | 117671 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; island reads well; walls and water fine |
| `cloud-factory` | 117013 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; extreme blue ambient (0.04,0.2,0.47), authentic; candidate for chroma limit |
| `seine-crossing` | 117934 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; heavy fog, flat stand-in trees |
| `cartersville-highschool` | 116911 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; flat stand-in props; spawns turned |
| `dawnville` | 117289 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; spawns turned (21 of 34); re-faced 2026-11-28 with solid props as walls (9 more of 34 turned); not re-judged |
| `hangar` | 117117 | ffa gungame tdm | 10 | judged 2026-11-28 | no flags or capture points in the BSP; the mirrored DANGER sign was the PaintedMetal017 stand-in (a photo of a sign, shown flipped by the mapper's texinfo), now MetalPlates009; overlay UVs verified correct; fog is now Source's linear depth fog (gs-map); not re-judged |
| `wild-west` | 117985 | ffa gungame tdm | 0 | judged 2026-11-28 | spawn warning: 1 spawn too high; town reads; sand terrain now sand_01 (was the MetalWalkway014 stand-in); 2 spawns re-faced with props as walls; not re-judged |
| `aimz-pool-stalker` | 116969 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; desk/bench are flat stand-ins; spawns turned off walls |
| `modern-shootout` | 117882 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; terrazzo/pier ok, flat stand-in trees |
| `nature-survival` | 117498 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; authentic white fog (end 38 m); whiteout reduced by ambient scaling, overview still fog-washed |
| `factory-secrets` | 117348 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; flat stand-in props |
| `alley` | 117149 | ffa gungame tdm | 1 | judged 2026-11-28 | spawn warning: few spawns; ok |
| `radiactivno` | 117553 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; heavy fog wash came from exponential fog; gs-map now draws Source's linear fog (start to end, sky clear); not re-judged |
| `ware` | 117115 | ffa gungame tdm | 1 | judged 2026-11-28 | spawn warning: 12 spawns too high; blue cast softened with a 1.2 ambient chroma limit; still dark and foggy from above |
| `backyard` | 117174 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; strong blue sky-ambient cast (authentic); ambient chroma limit 1.2 (rules/<id>/environment.json) |
| `frostfire` | 117373 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; dark interiors, flat stand-ins |
| `tunnel-rats` | 117832 | ffa gungame tdm | 0 | judged 2026-11-28 | spawn warning: 1 spawn too high; blue cast softened with a 1.2 ambient chroma limit; wood and metal read |
| `dust-factory` | 117334 | ffa gungame tdm | 1 | judged 2026-11-28 | spawn warning: 5 spawns set too high; flat stand-in buildings and trees |
| `whitehouse` | 117736 | ffa gungame tdm | 3 | judged 2026-11-28 | no flags or capture points in the BSP; courtyard, building and props read well; stand-in truck/trees are flat |
| `mansion` | 117058 | ffa gungame tdm | 0 | judged 2026-11-28 | no flags or capture points in the BSP; tan/ochre cast, flat stand-in props |
| `oxe-battleground` | 117902 | ffa gungame tdm | 7 | judged 2026-11-28 | no flags or capture points in the BSP; blue cast, walls ok |
| `texture-crazy-run` | 117644 | ffa gungame tdm | 1 | judged 2026-11-28 | spawn warning: 1 spawn faces a wall; maze and brick read well; one spawn faces a wall |
| `chupong-mountain` | 117008 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; hedge maze and pines read well; spawns close to hedges |
| `industrial-beta` | 117425 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; blue cast, fog-washed overview |
| `militia-anticover` | 117059 | ffa gungame tdm | 1 | judged 2026-11-28 | spawn warning: 3 spawns too high; dark flat stand-in boxes, terrain ok |
| `poolhouse` | 117545 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; blue cast, ok |
| `mendrion` | 117476 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; corridors, crates and pool read well |
| `steamlab-fix` | 117613 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; dark, yellow floor oversaturated |
| `tension` | 117639 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; orange wash came from exponential fog, now Source's linear fog (gs-map); the DANGER sign was the PaintedMetal017 stand-in, now MetalPlates009; not re-judged |
| `devtown` | 117045 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; ok |
| `deserted` | 117302 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; ok, fog-washed overview |
| `karnak` | 117438 | ffa gungame tdm | 0 | judged 2026-11-28 | no flags or capture points in the BSP; dark blue cast, water ok |
| `abandoned-house` | 116922 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; plausible |
| `warehouse-atx` | 117980 | ffa gungame tdm | 2 | judged 2026-11-28 | no flags or capture points in the BSP; blue wash came from exponential fog, now Source's linear fog (gs-map); props and roof read; not re-judged |
| `destruction` | 117306 | ffa gungame tdm | 1 | judged 2026-11-28 | no flags or capture points in the BSP; ok |

### Re-fetched with unar (branch `fix-failed-maps-1`)

| Map | Reason |
| --- | --- |
| dm_moron (117485) | the BSP's entity lump is empty: no spawns, nothing to play; ask the author for an unprotected build |
## Day of Defeat: Source maps (branch `maps-dod-1`)

Same pipeline (`gs-map-convert/tools/gb_batch.py`: fetch, convert, orig, readme). Capture points come from `dod_control_point` / `dod_capture_area`, mapped to the `control_points` schema (default owner 1 = Allies = blue, 2 = Axis = red; spawns from `info_player_allies` / `info_player_axis`). 19 of 25 ids converted. Modes: ffa tdm gungame, control points. Not done: moving props (mover runtime), GPU look pass, full `./game.sh test`.

Converted: adanti, caen-b07, cherbourg, churchyard, coire-rc3, dijon, goodwood, harrington, kolsch, lennon, marseilles, pacific-b1, salerno, snowbridge-explode, strand, sturm, stuttgart, vigilance, wn71, anvil, hill-classic, tunisia, farmers, daybreak, omaha-v2.

Known spawn failures (`tools/spawns_known.json`): harrington 29 and kolsch 16 spawns sit more than 96 units above the probed floor (raised walkways).

Id 64811: the owner list gave it for both Harrionton and Vigilance. It is `dod_vigilance`; Harrington is `dod_harrington` (64215, used; 64216 and 64217 are alternates).

### Previously listed as not converted

Anvil, Hill Classic, Tunisia, Farmers, Daybreak ("entity lump zeroed") and Omaha v2 ("no BSP in the archive") were all the same extraction bug (old RAR methods, bsdtar/7z zero-fill); `gb_batch.py` extracts with `unar` first and all six are converted (branch `review-dod-1`).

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

### Re-fetched with unar (branch `fix-failed-maps-1`)

dm_moron (117485) was recorded as having an empty entity lump; the RAR was extracted wrongly (see the CTF section). It is converted now.

| Map id | GameBanana id | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `dm-moron` | 117485 | ffa gungame tdm | 0 | not viewed yet | no flags or capture points in the BSP |
