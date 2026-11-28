#!/bin/bash
# convert_gb.sh <map id> <gamebanana mod id> [bsp name]  — run from the fc-dm-maps root.
# After tools/gb_ingest.py (gs-map-convert) downloaded the mod into incoming/gb/<mod>.
# Copies the BSP to sources/, writes zones/<id>.json, imports, registers, regens the world.
set -eu
ID="$1"; MOD="$2"; GS="${GSBSP_PATH:-$HOME/godot/gs-map-convert}"
D=/home/gamedev/projects/mapsrc/incoming/gb/$MOD
BSP="$(find "$D/x" -iname "${3:-*}.bsp" | head -1)"; [ -n "$BSP" ] || { echo "no bsp"; exit 1; }
AUTHOR="$(python3 -P -c 'import json,sys;print(json.load(open(sys.argv[1]))["author"])' "$D/meta.json")"
cp "$BSP" "sources/${ID//-/_}.bsp"
python3 -P "$GS/tools/ctf_zone.py" "$BSP" --id "$ID" --author "$AUTHOR" --page "https://gamebanana.com/mods/$MOD" --zones-dir zones
python3 -P "$HOME/godot/game-airdrift/tools/bsp_import.py" "$BSP" maps --id "$ID" --zones-dir zones >/dev/null
python3 -P tools/register_map.py "$ID" "$AUTHOR" "$MOD"
HEAVY= GSBSP_PATH="$GS" tools/regen_worlds.sh "$ID" | tail -1
tail -3 "/tmp/regen-$ID.log" | grep -E "GAMEPLAY|unmapped" || true
