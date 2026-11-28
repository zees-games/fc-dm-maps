![FC Deathmatch Maps banner](https://raw.githubusercontent.com/zees-games/fc-dm-maps/main/docs/banner.png)

Deathmatch and gun game maps for [Fatal Contact](https://github.com/zees-games/game-fatal-contact) (FC), imported from community maps. Its sibling pack is fc-surf-dm-maps.

Every map is somebody else's work, imported so it can be played again. Each one is credited below, in `maps.json`, and on screen when a server changes to it. If you made one of these maps and want it credited differently or taken down, open an issue and it will be done.

## What is in it

| Path | Contents |
| --- | --- |
| `maps/` | The imported maps (not stored in git, see "Getting the maps") |
| `maps.json` | The list of maps with author and source |
| `zones/<id>.json` | Per-map attribution, kind and the modes it can host |
| `licence.json` | Licence record per map |
| `content.lock.json` | Pins each map's published pack |
| `tools/` | Pack staging and checks |

Each map is its own signed pack, `gamemann/<map id>`. All of them are listed under this repository's one Workshop page. Releases are made by tagging the repository (`.github/workflows/release.yml`).

## Getting the maps

The map files are not in git. `content.lock.json` pins each map's pack, so `../gs-bootstrap/bootstrap.sh` (or `./fetch-content.sh` here) fills `maps/`. Fatal Contact reads them through its `maps/imported_dm` link.

To offer them on a server, name them in the server's `cfg/server/content/overrides.yml`, one line per map in `maps.json`. Ids use hyphens because the site refuses an underscore in the repository segment.

```yaml
games:
  game-fatal-contact:   # the Fatal Contact project directory
    maps:
      add:
        - gamemann/aim-forts
        - gamemann/gg-canyon
        # ... one line per map in maps.json
```

## Which maps host which modes

A map's `modes` list (from `zones/<id>.json`) names the modes it can host. Without a list a map hosts free-for-all and gun game, since team modes need tagged spawns and imported maps have no objectives.

| Map | Modes |
| --- | --- |
| `cp-orange-x3` | free-for-all, gun game, snipers, team deathmatch, capture the flag |
| `ctf-bball2` | free-for-all, gun game, snipers, team deathmatch, capture the flag |
| `ctf-magnetic` | free-for-all, gun game, snipers, team deathmatch, capture the flag |
| `ctf-well2` | free-for-all, gun game, snipers, team deathmatch, capture the flag |
| `ctf-pirate-ship` | free-for-all, gun game, snipers, team deathmatch, capture the flag |
| `ctf-hall-of-death` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-royal-b3` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-bank-job` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-dark-tower` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-skating-rink` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-barn` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-operative` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-atrophy` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-100-yards` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-freezers-v2` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-installation-v2` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-canyon-final` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-cruise-b3a` | free-for-all, gun game, team deathmatch, capture the flag |
| `ctf-aerospace-b4` | free-for-all, gun game, snipers, team deathmatch, capture the flag |
| `cp-haarp` | free-for-all, gun game, snipers, team deathmatch, control points |
| `ctf-powerhouse-final` | free-for-all, gun game, snipers, team deathmatch, capture the flag |
| `cp-orange-z7` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-orange-final` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-orange-vertical` | free-for-all, gun game, team deathmatch, control points |
| `cp-glacier-rc6` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-redfort-b3` | free-for-all, gun game, team deathmatch, control points |
| `cp-wolf` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-warpath2` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-process` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-science2` | free-for-all, gun game, team deathmatch, control points |
| `cp-toystore` | free-for-all, gun game, team deathmatch, control points |
| `cp-balloon-race` | free-for-all, gun game, team deathmatch, control points |
| `cp-2skyscraper` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-shock` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-train` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-beach-invasion` | free-for-all, gun game, team deathmatch, control points |
| `cp-artpass-ym` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-box-killer` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-station` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-overflow-v4` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-gallery-b1` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-degrootkeep-v2` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-corporation-b3` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-gold-rush` | free-for-all, gun game, team deathmatch, control points |
| `cp-whitebase-v1` | free-for-all, gun game, team deathmatch, control points |
| `cp-treehouse` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-lost` | free-for-all, gun game, team deathmatch, control points |
| `cp-orange-superfort-tbr` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-frantic-factory` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cp-orange-horizon` | free-for-all, gun game, team deathmatch, control points |
| `kolsch` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `strand` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `salerno` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `wn71` | free-for-all, gun game, team deathmatch, control points |
| `stuttgart` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `coire-rc3` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `lennon` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `marseilles` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `caen-b07` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `sturm` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `adanti` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `cherbourg` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `snowbridge-explode` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `goodwood` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `churchyard` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `dijon` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `vigilance` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `pacific-b1` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `harrington` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `anvil` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `hill-classic` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `tunisia` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `farmers` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `daybreak` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| `omaha-v2` | free-for-all, gun game, team deathmatch, control points, capture the flag |
| every other map | free-for-all and gun game |

Capture the flag needs room: each base needs its own spawns and a flag home, and the walk between flags should take over 20 seconds at run speed (about 60 m). `cp-orange-x3` and the converted GameBanana CTF maps (see docs/conversion-status.md) are large enough.

`cp-orange-x3` is a Team Fortress 2 control point map. Every Valve texture and model is replaced by a free one (CC0), and none of the original art ships. Its team spawns become `red` and `blue` spawns, and `zones/cp-orange-x3.json` places a flag marker at each side's last control point.

## Quality and ongoing improvement

The models, textures, animations, sounds and maps in this pack are improved automatically and recursively by AI agents. [Nightly](https://github.com/gamemann/nightly) keeps a board of improvement items. Agents pick up an item, make the change, render fresh frames and check them with a visual judge. Judge findings become new items, and the loop repeats until the result is production quality. Improvements ship as new pack versions, and the screenshots in this README are re-shot each time. Some assets are still low quality today.

## Credits

The maps are GameBanana uploads under the site's default licence, CC BY-NC-ND 4.0, except where the table says otherwise. They are published under the credited-community-map exception in `licence.json`, with this credit, the source link and the removal offer.

| Map | Author | Source | Licence |
| --- | --- | --- | --- |
| `aim-forts` | NoBuxs | https://gamebanana.com/mods/116937 | CC BY-NC-ND 4.0 |
| `blackhawkdown` | Cc_NIPPER | https://gamebanana.com/mods/116994 | CC BY-NC-ND 4.0 |
| `crackhouse` | unknown | user-supplied archive, no source page | CC BY-NC-ND 4.0 |
| `dm-hot-cn-v1` | seigneurdesombres | https://gamebanana.com/mods/117417 | CC BY-NC-ND 4.0 |
| `dm-industrial-gamma` | warhawk3407 | https://gamebanana.com/mods/117427 | CC BY-NC-ND 4.0 |
| `dm-morpheus` | mr-thermaltake | https://gamebanana.com/mods/117486 | CC BY-NC-ND 4.0 |
| `dm-overwatch` | LikeMike213 | https://gamebanana.com/mods/117534 | CC BY-NC-ND 4.0 |
| `dm-scarletdevilmansion` | Deity Link | https://gamebanana.com/mods/117571 | CC BY-NC-ND 4.0 |
| `gg-canyon` | Devi8 | https://gamebanana.com/mods/134054 | CC BY-NC-ND 4.0 |
| `gg-fy-snow` | s1nk0 | https://gamebanana.com/mods/135022 | CC BY-NC-ND 4.0 |
| `gg-garage` | SGT_kick_ur_ass | https://gamebanana.com/mods/135049 | CC BY-NC-ND 4.0 |
| `gg-krusty-krab` | FireWavezZ | https://gamebanana.com/mods/135508 | CC BY-NC-ND 4.0 |
| `gg-lego-arena` | Jevan | https://gamebanana.com/mods/135558 | CC BY-NC-ND 4.0 |
| `gg-punishment` | Karatekaefer | https://gamebanana.com/mods/136211 | CC BY-NC-ND 4.0 |
| `gg-simpsons-x` | BasicAir | https://gamebanana.com/mods/136613 | CC BY-NC-ND 4.0 |
| `gg-woods` | X-tr3m3r | https://gamebanana.com/mods/137426 | CC BY-NC-ND 4.0 |
| `welcometomexicov6` | zaki90 | https://gamebanana.com/mods/117984 | CC BY-NC-ND 4.0 |
| `cp-orange-x3` | White wolf, GGODD2, renguard, mwhahaha (Orange_X variant; wiki: https://wiki.teamfortress.com/wiki/Orange_X) | https://gamebanana.com/mods/69885 | CC BY-NC-ND 4.0 |
| `ctf-bball2` | greenridge | https://gamebanana.com/mods/70551 | CC BY-NC-ND 4.0 |
| `ctf-magnetic` | Acegikmo | https://gamebanana.com/mods/70829 | CC BY-NC-ND 4.0 |
| `ctf-well2` | Ghost136115 | https://gamebanana.com/mods/71135 | CC BY-NC-ND 4.0 |
| `ctf-pirate-ship` | Snuffles10155 | https://gamebanana.com/mods/70899 | CC BY-NC-ND 4.0 |
| `ctf-aerospace-b4` | arhurt | https://gamebanana.com/mods/70511 | CC BY-NC-ND 4.0 |
| `cp-haarp` | Dr. Spud | https://gamebanana.com/mods/70766 | CC BY-NC-ND 4.0 |
| `ctf-powerhouse-final` | Noggin | https://gamebanana.com/mods/70907 | CC BY-NC-ND 4.0 |
| `cp-orange-z7` | xDarkBirdx | https://gamebanana.com/mods/69907 | CC BY-NC-ND 4.0 |
| `cp-orange-final` | temion | https://gamebanana.com/mods/69835 | CC BY-NC-ND 4.0 |
| `cp-orange-vertical` | Ztride | https://gamebanana.com/mods/69879 | CC BY-NC-ND 4.0 |
| `cp-glacier-rc6` | Acegikmo | https://gamebanana.com/mods/69577 | CC BY-NC-ND 4.0 |
| `cp-redfort-b3` | mrmof | https://gamebanana.com/mods/69979 | CC BY-NC-ND 4.0 |
| `cp-wolf` | ts2do | https://gamebanana.com/mods/70223 | CC BY-NC-ND 4.0 |
| `cp-warpath2` | sacrifist | https://gamebanana.com/mods/70200 | CC BY-NC-ND 4.0 |
| `cp-process` | Deadman | https://gamebanana.com/mods/69953 | CC BY-NC-ND 4.0 |
| `cp-science2` | Shmitz | https://gamebanana.com/mods/70027 | CC BY-NC-ND 4.0 |
| `cp-toystore` | Kev_Boy | https://gamebanana.com/mods/70353 | CC BY-NC-ND 4.0 |
| `cp-balloon-race` | Chuckstar | https://gamebanana.com/mods/69142 | CC BY-NC-ND 4.0 |
| `cp-2skyscraper` | Termaximus | https://gamebanana.com/mods/69226 | CC BY-NC-ND 4.0 |
| `cp-shock` | Snipergen | https://gamebanana.com/mods/69195 | CC BY-NC-ND 4.0 |
| `cp-train` | UndeadSpectre | https://gamebanana.com/mods/69230 | CC BY-NC-ND 4.0 |
| `cp-beach-invasion` | Boneyard | https://gamebanana.com/mods/69294 | CC BY-NC-ND 4.0 |
| `cp-artpass-ym` | Youme | https://gamebanana.com/mods/69135 | CC BY-NC-ND 4.0 |
| `cp-box-killer` | ts2do | https://gamebanana.com/mods/69325 | CC BY-NC-ND 4.0 |
| `cp-station` | Youme | https://gamebanana.com/mods/70085 | CC BY-NC-ND 4.0 |
| `cp-overflow-v4` | Predulus | https://gamebanana.com/mods/69921 | CC BY-NC-ND 4.0 |
| `cp-gallery-b1` | Brainsample | https://gamebanana.com/mods/69570 | CC BY-NC-ND 4.0 |
| `cp-degrootkeep-v2` | JBEZORG | https://gamebanana.com/mods/69446 | CC BY-NC-ND 4.0 |
| `cp-towerbridge` | dertend2000 | https://gamebanana.com/mods/70130 | CC BY-NC-ND 4.0 |
| `cp-corporation-b3` | TheHawk | https://gamebanana.com/mods/69410 | CC BY-NC-ND 4.0 |
| `cp-gold-rush` | Tehk | https://gamebanana.com/mods/70272 | CC BY-NC-ND 4.0 |
| `cp-whitebase-v1` | dertend2000 | https://gamebanana.com/mods/70213 | CC BY-NC-ND 4.0 |
| `cp-treehouse` | Gonfin | https://gamebanana.com/mods/70154 | CC BY-NC-ND 4.0 |
| `cp-lost` | delrio | https://gamebanana.com/mods/69720 | CC BY-NC-ND 4.0 |
| `cp-orange-superfort-tbr` | OranjeHazelnoot | https://gamebanana.com/mods/69864 | CC BY-NC-ND 4.0 |
| `cp-frantic-factory` | DevBat | https://gamebanana.com/mods/69556 | CC BY-NC-ND 4.0 |
| `cp-orange-horizon` | Ztride | https://gamebanana.com/mods/69843 | CC BY-NC-ND 4.0 |
| `ctf-hall-of-death` | Cc_NIPPER | https://gamebanana.com/mods/70768 | CC BY-NC-ND 4.0 |
| `ctf-royal-b3` | Redfox431 | https://gamebanana.com/mods/70961 | CC BY-NC-ND 4.0 |
| `ctf-bank-job` | DWILL | https://gamebanana.com/mods/70536 | CC BY-NC-ND 4.0 |
| `ctf-dark-tower` | Z00L | https://gamebanana.com/mods/70396 | CC BY-NC-ND 4.0 |
| `ctf-skating-rink` | Beetle | https://gamebanana.com/mods/71051 | CC BY-NC-ND 4.0 |
| `ctf-barn` | Yotho | https://gamebanana.com/mods/70539 | CC BY-NC-ND 4.0 |
| `ctf-operative` | Emeriastone | https://gamebanana.com/mods/70871 | CC BY-NC-ND 4.0 |
| `ctf-atrophy` | MangyCarface | https://gamebanana.com/mods/70400 | CC BY-NC-ND 4.0 |
| `ctf-100-yards` | Chiuey | https://gamebanana.com/mods/70448 | CC BY-NC-ND 4.0 |
| `ctf-freezers-v2` | woodbulb | https://gamebanana.com/mods/70737 | CC BY-NC-ND 4.0 |
| `ctf-installation-v2` | cybris | https://gamebanana.com/mods/70794 | CC BY-NC-ND 4.0 |
| `ctf-canyon-final` | Darkea | https://gamebanana.com/mods/70596 | CC BY-NC-ND 4.0 |
| `ctf-cruise-b3a` | Narkissus | https://gamebanana.com/mods/70649 | CC BY-NC-ND 4.0 |
| `kolsch` | Klink | https://gamebanana.com/mods/64306 | CC BY-NC-ND 4.0 |
| `strand` | DustinDiamond | https://gamebanana.com/mods/64707 | CC BY-NC-ND 4.0 |
| `salerno` | BigDog | https://gamebanana.com/mods/64625 | CC BY-NC-ND 4.0 |
| `wn71` | charlestonn | https://gamebanana.com/mods/64835 | CC BY-NC-ND 4.0 |
| `stuttgart` | BigDog | https://gamebanana.com/mods/64717 | CC BY-NC-ND 4.0 |
| `coire-rc3` | dartspants | https://gamebanana.com/mods/64029 | CC BY-NC-ND 4.0 |
| `lennon` | MiStErMT | https://gamebanana.com/mods/64323 | CC BY-NC-ND 4.0 |
| `marseilles` | Spas 12 | https://gamebanana.com/mods/64347 | CC BY-NC-ND 4.0 |
| `caen-b07` | MiStErMT | https://gamebanana.com/mods/64974 | CC BY-NC-ND 4.0 |
| `sturm` | Hptm.Franz | https://gamebanana.com/mods/64716 | CC BY-NC-ND 4.0 |
| `adanti` | Steaky | https://gamebanana.com/mods/63826 | CC BY-NC-ND 4.0 |
| `cherbourg` | BigDog | https://gamebanana.com/mods/64005 | CC BY-NC-ND 4.0 |
| `snowbridge-explode` | psychocoder | https://gamebanana.com/mods/64898 | CC BY-NC-ND 4.0 |
| `goodwood` | BigDog | https://gamebanana.com/mods/64199 | CC BY-NC-ND 4.0 |
| `churchyard` | Guest | https://gamebanana.com/mods/64012 | CC BY-NC-ND 4.0 |
| `dijon` | Guest | https://gamebanana.com/mods/64073 | CC BY-NC-ND 4.0 |
| `vigilance` | SGT_kick_ur_ass | https://gamebanana.com/mods/64811 | CC BY-NC-ND 4.0 |
| `pacific-b1` | cheese-sarnie | https://gamebanana.com/mods/64539 | CC BY-NC-ND 4.0 |
| `harrington` | the_kyom | https://gamebanana.com/mods/64215 | CC BY-NC-ND 4.0 |
| `anvil` | Guest | https://gamebanana.com/mods/63848 | CC BY-NC-ND 4.0 |
| `hill-classic` | BigDog | https://gamebanana.com/mods/64229 | CC BY-NC-ND 4.0 |
| `tunisia` | BigDog | https://gamebanana.com/mods/64783 | CC BY-NC-ND 4.0 |
| `farmers` | BigDog | https://gamebanana.com/mods/64136 | CC BY-NC-ND 4.0 |
| `daybreak` | Guest | https://gamebanana.com/mods/64057 | CC BY-NC-ND 4.0 |
| `omaha-v2` | Guest | https://gamebanana.com/mods/64382 | CC BY-NC-ND 4.0 |

| `3houses` | JohnSmith | https://gamebanana.com/mods/117132 | CC BY-NC-ND 4.0 |
| `operation-925` | DIAV333L | https://gamebanana.com/mods/117899 | CC BY-NC-ND 4.0 |
| `hangumhigh` | BigDog | https://gamebanana.com/mods/117405 | CC BY-NC-ND 4.0 |
| `tropic-wars` | Aynekko | https://gamebanana.com/mods/117671 | CC BY-NC-ND 4.0 |
| `cloud-factory` | doodle550 | https://gamebanana.com/mods/117013 | CC BY-NC-ND 4.0 |
| `seine-crossing` | Kojin1 | https://gamebanana.com/mods/117934 | CC BY-NC-ND 4.0 |
| `cartersville-highschool` | Guest | https://gamebanana.com/mods/116911 | CC BY-NC-ND 4.0 |
| `dawnville` | Trepiggsvine | https://gamebanana.com/mods/117289 | CC BY-NC-ND 4.0 |
| `hangar` | Joheskiller | https://gamebanana.com/mods/117117 | CC BY-NC-ND 4.0 |
| `wild-west` | munnibhai | https://gamebanana.com/mods/117985 | CC BY-NC-ND 4.0 |
| `aimz-pool-stalker` | Z-O-M-B-I-E | https://gamebanana.com/mods/116969 | CC BY-NC-ND 4.0 |
| `modern-shootout` | Shreddly599 | https://gamebanana.com/mods/117882 | CC BY-NC-ND 4.0 |
| `nature-survival` | xxxslayerxxx | https://gamebanana.com/mods/117498 | CC BY-NC-ND 4.0 |
| `factory-secrets` | Minerr | https://gamebanana.com/mods/117348 | CC BY-NC-ND 4.0 |
| `alley` | Guest | https://gamebanana.com/mods/117149 | CC BY-NC-ND 4.0 |
| `radiactivno` | Stene | https://gamebanana.com/mods/117553 | CC BY-NC-ND 4.0 |
| `ware` | Zafus | https://gamebanana.com/mods/117115 | CC BY-NC-ND 4.0 |
| `backyard` | stopper | https://gamebanana.com/mods/117174 | CC BY-NC-ND 4.0 |
| `frostfire` | Guest | https://gamebanana.com/mods/117373 | CC BY-NC-ND 4.0 |
| `tunnel-rats` | munnibhai | https://gamebanana.com/mods/117832 | CC BY-NC-ND 4.0 |
| `dust-factory` | Adr1an | https://gamebanana.com/mods/117334 | CC BY-NC-ND 4.0 |
| `whitehouse` | MadHod | https://gamebanana.com/mods/117736 | CC BY-NC-ND 4.0 |
| `mansion` | munnibhai | https://gamebanana.com/mods/117058 | CC BY-NC-ND 4.0 |
| `oxe-battleground` | nanosuit434 | https://gamebanana.com/mods/117902 | CC BY-NC-ND 4.0 |
| `texture-crazy-run` | .:.BeCool.:. | https://gamebanana.com/mods/117644 | CC BY-NC-ND 4.0 |
| `chupong-mountain` | jigen | https://gamebanana.com/mods/117008 | CC BY-NC-ND 4.0 |
| `industrial-beta` | warhawk3407 | https://gamebanana.com/mods/117425 | CC BY-NC-ND 4.0 |
| `militia-anticover` | Scarthman | https://gamebanana.com/mods/117059 | CC BY-NC-ND 4.0 |
| `poolhouse` | RubiX | https://gamebanana.com/mods/117545 | CC BY-NC-ND 4.0 |
| `mendrion` | xXNandinhoXx | https://gamebanana.com/mods/117476 | CC BY-NC-ND 4.0 |
| `steamlab-fix` | Mr.Who | https://gamebanana.com/mods/117613 | CC BY-NC-ND 4.0 |
| `tension` | Vasez | https://gamebanana.com/mods/117639 | CC BY-NC-ND 4.0 |
| `devtown` | Turdsack | https://gamebanana.com/mods/117045 | CC BY-NC-ND 4.0 |
| `deserted` | Plum/Moofinz | https://gamebanana.com/mods/117302 | CC BY-NC-ND 4.0 |
| `karnak` | Kimchi | https://gamebanana.com/mods/117438 | CC BY-NC-ND 4.0 |
| `abandoned-house` | anyproblems123 | https://gamebanana.com/mods/116922 | CC BY-NC-ND 4.0 |
| `warehouse-atx` | ReapFreak | https://gamebanana.com/mods/117980 | CC BY-NC-ND 4.0 |
| `destruction` | Jackettie | https://gamebanana.com/mods/117306 | CC BY-NC-ND 4.0 |
| `dm-moron` | mr-thermaltake | https://gamebanana.com/mods/117485 | CC BY-NC-ND 4.0 |
| `ctf-convoy-v2` | jahrain | https://gamebanana.com/mods/70635 | CC BY-NC-ND 4.0 |
| `ctf-outset` | doodle550 | https://gamebanana.com/mods/70883 | CC BY-NC-ND 4.0 |
| `ctf-convoy` | jahrain | https://gamebanana.com/mods/70634 | CC BY-NC-ND 4.0 |

If you made one of these maps and want it removed, open an issue at https://github.com/zees-games/fc-dm-maps/issues.
