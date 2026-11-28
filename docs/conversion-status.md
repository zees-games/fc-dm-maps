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
| cp-gold-rush | [70272](https://gamebanana.com/mods/70272) | Tehk | ffa, tdm, gungame, cp | 0 | 0 |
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
| `ctf-magnetic` | 70829 | ffa gungame snipers tdm ctf | 12 | 2026-11-28: black wall-panel gaps were metal/ibeam001/002 mapped to the alpha grate; remapped to steel plate (rules/pbr/textures.tsv), re-render queued. Black sky is authored (toolsblack). Box stand-ins for 12 models remain | |
| `ctf-well2` | 71135 | ffa gungame snipers tdm ctf | 12 | 2026-11-28: ok, re-viewed: textured multi-level interior, sky and glass fine | 16 models unmapped (boxes) |
| `ctf-pirate-ship` | 70899 | ffa gungame snipers tdm ctf | 16 | ok: two ships on water | 10 textures unmapped |
| `ctf-aerospace-b4` | 70511 | ffa gungame snipers tdm ctf | 11 | 2026-11-28: ok interior; overview grey is the map's own fog (end 64 m) seen from the far overview camera, not a missing shell | 27 models unmapped; red 16 / blue 12 spawns |
| `ctf-powerhouse-final` | 70907 | ffa gungame snipers tdm ctf | 13 | 2026-11-28: ok interior; overview grey is the map's own fog (start 40, end 65 m) from the far camera, not an unlit shell; only 3 sky3d surfaces, all textured | |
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

### Re-fetched with unar (branch `fix-failed-maps-1`)

Convoy v2 and Outset were recorded as unconvertible (zeroed entity lump). That was an extraction bug: bsdtar and 7z write zero-filled files for old RAR methods, `unar` extracts them whole (`gb_batch.py` now tries it first). Convoy (70634, the first version, its BSP was 0 bytes) came out of the same archive family and is added too.

| Map id | GameBanana | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `ctf-convoy-v2` | 70635 | ffa gungame tdm ctf | 13 | not viewed yet | 2 flags from the BSP |
| `ctf-outset` | 70883 | ffa gungame tdm ctf | 8 | not viewed yet | 2 flags from the BSP |
| `ctf-convoy` | 70634 | ffa gungame tdm ctf | 13 | not viewed yet | 2 flags from the BSP; first version of Convoy |

## Day of Defeat: Source maps (branch `maps-dod-1`)

Same pipeline (`gs-map-convert/tools/gb_batch.py`: fetch, convert, orig, readme). Capture points come from `dod_control_point` / `dod_capture_area`, mapped to the `control_points` schema (default owner 1 = Allies = blue, 2 = Axis = red; spawns from `info_player_allies` / `info_player_axis`). 19 of 25 ids converted. Modes: ffa tdm gungame, control points. Not done: moving props (mover runtime), GPU look pass, full `./game.sh test`.

Converted: adanti, caen-b07, cherbourg, churchyard, coire-rc3, dijon, goodwood, harrington, kolsch, lennon, marseilles, pacific-b1, salerno, snowbridge-explode, strand, sturm, stuttgart, vigilance, wn71, anvil, hill-classic, tunisia, farmers, daybreak, omaha-v2.

Known spawn failures (`tools/spawns_known.json`): harrington 29 and kolsch 16 spawns sit more than 96 units above the probed floor (raised walkways).

Id 64811: the owner list gave it for both Harrionton and Vigilance. It is `dod_vigilance`; Harrington is `dod_harrington` (64215, used; 64216 and 64217 are alternates).

### Previously listed as not converted

Anvil, Hill Classic, Tunisia, Farmers, Daybreak ("entity lump zeroed") and Omaha v2 ("no BSP in the archive") were all the same extraction bug (old RAR methods, bsdtar/7z zero-fill); `gb_batch.py` extracts with `unar` first and all six are converted (branch `review-dod-1`).

## Deathmatch / GunGame maps (branch `maps-dm-1`)

| Map id | GameBanana id | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `3houses` | 117132 | ffa gungame tdm | 3 | not viewed yet | no flags or capture points in the BSP |
| `operation-925` | 117899 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `hangumhigh` | 117405 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `tropic-wars` | 117671 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `cloud-factory` | 117013 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `seine-crossing` | 117934 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `cartersville-highschool` | 116911 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `dawnville` | 117289 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `hangar` | 117117 | ffa gungame tdm | 10 | not viewed yet | no flags or capture points in the BSP |
| `wild-west` | 117985 | ffa gungame tdm | 0 | not viewed yet | spawn warning: 1 spawn too high |
| `aimz-pool-stalker` | 116969 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `modern-shootout` | 117882 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `nature-survival` | 117498 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `factory-secrets` | 117348 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `alley` | 117149 | ffa gungame tdm | 1 | not viewed yet | spawn warning: few spawns |
| `radiactivno` | 117553 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `ware` | 117115 | ffa gungame tdm | 1 | not viewed yet | spawn warning: 12 spawns too high |
| `backyard` | 117174 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `frostfire` | 117373 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `tunnel-rats` | 117832 | ffa gungame tdm | 0 | not viewed yet | spawn warning: 1 spawn too high |
| `dust-factory` | 117334 | ffa gungame tdm | 1 | not viewed yet | spawn warning: 5 spawns set too high |
| `whitehouse` | 117736 | ffa gungame tdm | 3 | not viewed yet | no flags or capture points in the BSP |
| `mansion` | 117058 | ffa gungame tdm | 0 | not viewed yet | no flags or capture points in the BSP |
| `oxe-battleground` | 117902 | ffa gungame tdm | 7 | not viewed yet | no flags or capture points in the BSP |
| `texture-crazy-run` | 117644 | ffa gungame tdm | 1 | not viewed yet | spawn warning: 1 spawn faces a wall |
| `chupong-mountain` | 117008 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `industrial-beta` | 117425 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `militia-anticover` | 117059 | ffa gungame tdm | 1 | not viewed yet | spawn warning: 3 spawns too high |
| `poolhouse` | 117545 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `mendrion` | 117476 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `steamlab-fix` | 117613 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `tension` | 117639 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `devtown` | 117045 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `deserted` | 117302 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `karnak` | 117438 | ffa gungame tdm | 0 | not viewed yet | no flags or capture points in the BSP |
| `abandoned-house` | 116922 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |
| `warehouse-atx` | 117980 | ffa gungame tdm | 2 | not viewed yet | no flags or capture points in the BSP |
| `destruction` | 117306 | ffa gungame tdm | 1 | not viewed yet | no flags or capture points in the BSP |

### Re-fetched with unar (branch `fix-failed-maps-1`)

dm_moron (117485) was recorded as having an empty entity lump; the RAR was extracted wrongly (see the CTF section). It is converted now.

| Map id | GameBanana id | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `dm-moron` | 117485 | ffa gungame tdm | 0 | not viewed yet | no flags or capture points in the BSP |