#!/bin/bash
# Build the INTERNAL `_orig` full-replica pack of each map (its own textures and models, original look): never published, never committed.
#   OUT=<dir> tools/make_orig.sh [map ids...]      default ids: every worlds/<id>; default OUT=~/projects/mapsrc/orig
# Writes $OUT/<id>_orig/<id>_orig.* (see gs-map-convert gsbsp/origtex.py, origmodels.py). Same sources and stores as regen_worlds.sh.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
BSP="${GSBSP_PATH:-$ROOT/../gs-map-convert}/bsp.py"
SRC="${SRC:-$ROOT/sources}"; GAME="${GAME:-arena}"; OUT="${OUT:-$HOME/projects/mapsrc/orig}"
STORES="$ROOT"; [ -d "$ROOT/.stores" ] && STORES="$ROOT/.stores"
ids=("$@"); [ ${#ids[@]} -eq 0 ] && ids=($(ls "$ROOT/worlds" | grep -v '\.md$\|\.json$'))
rc=0
for m in "${ids[@]}"; do
    f="$(find "$SRC/" -maxdepth 2 \( -iname "*$m.bsp" -o -iname "*${m//-/_}.bsp" \) | head -1)"
    [ -z "$f" ] && { echo "$m NO SOURCE"; rc=1; continue; }
    mkdir -p "$OUT/${m}_orig"
    timeout 1800 python3 -P "$BSP" regen "$(sha256sum "$f" | cut -c1-16)" --name "${m}_orig" --out "$OUT/${m}_orig/${m}_orig" \
        --pbr-store "$STORES/pbr-library" --model-store "$STORES/model-library" --orig-textures --orig-models \
        > "${TMPDIR:-/tmp}/orig-$m.log" 2>&1 < /dev/null
    r=$?; [ $r -ne 0 ] && rc=1
    echo "$m exit $r"
done
exit $rc
