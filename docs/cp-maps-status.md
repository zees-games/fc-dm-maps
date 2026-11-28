# Control Point maps from GameBanana: conversion status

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
