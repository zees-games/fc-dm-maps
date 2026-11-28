# Conversion status

Per-map state of the GameBanana batch (nightly item `fc-owner-maps-batch-2026-11-28`). Every map here has a converted world in `worlds/<id>` (free PBR textures and library models; the source stays in the internal store, never in a pack), a `zones/<id>.json` with credit, modes and team spawns, and rows in `maps.json`, `licence.json` and the README. Pipeline: `gs-map-convert/tools/gb_ingest.py <mod id>`, then `tools/convert_gb.sh <id> <mod id>` (zone, import, register, regen).

"Gameplay lost" is the converter's `gameplay_lost` count for entities and logic with no runtime equivalent yet (moving props, filters, unknown classes); "Look" is the visual check of a screenshot.

## Capture the flag stream

| Map id | GameBanana | Modes | Gameplay lost | Look | Notes |
| --- | --- | --- | --- | --- | --- |
| `ctf-bball2` | 70551 | ffa gungame snipers tdm ctf | 9 | ok: sand court, backboards visible | |
| `ctf-magnetic` | 70829 | ffa gungame snipers tdm ctf | 12 | ok; black wall-panel gaps, box stand-ins for 12 models | |
| `ctf-well2` | 71135 | ffa gungame snipers tdm ctf | 12 | ok: textured multi-level interior | 16 models unmapped (boxes) |
| `ctf-pirate-ship` | 70899 | ffa gungame snipers tdm ctf | 16 | ok: two ships on water | 10 textures unmapped |
| `ctf-canyon-a1` | 70592 | ffa gungame snipers tdm ctf | 5 | ok: canyon, flat colour blocks | |
| `ctf-aerospace-b4` | 70511 | ffa gungame snipers tdm ctf | 11 | ok interior; overview camera sits in fog shell | 27 models unmapped; red 16 / blue 12 spawns |
| `ctf-cruise-b1` | 70648 | ffa gungame snipers tdm ctf | 10 | ok: liner on sea, interior viewed | GameBanana has b1, the list named b3a |
| `ctf-powerhouse-final` | 70907 | ffa gungame snipers tdm ctf | 13 | ok interior; overview shows unlit grey shell | |
| `cp-haarp` | 70766 | ffa gungame snipers tdm cp | 43 | screenshot pending | listed as CTF, but it is a 6-point control point map with no flags |

## Not converted yet

| Map | Reason |
| --- | --- |
| Convoy v2 (70634), Outset | RAR4 archives: bsdtar and 7z cannot extract them, `unrar` is not installed |
| 70539, 70871, 70794 | GameBanana download timed out (504); retry `tools/gb_ingest.py` |
| Hall of Death, Royal b3, Bank Job, Dark Tower, Skating Rink, Atrophy, 100 Yards, Freezers v2, Barn, Operative, Installation v2 | no GameBanana id known; search by name found nothing |
