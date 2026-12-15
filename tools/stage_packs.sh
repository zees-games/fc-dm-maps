#!/bin/bash
# stage_packs.sh OUT [id...] : one directory per map = maps/<id>/ plus worlds/<id>/ with the library models it draws in worlds/<id>/models/.
# A delivered pack has no model-library beside it, so without the bundle every library prop is a box or missing.
#
# PUBLISH RULE (owner policy: licensed textures must be mapped to free/open/own assets): maps/<id>/textures/ is the importer's
# decode of the textures in the SOURCE map's pakfile (third-party or Valve art, no mapping) and is NEVER copied into a pack.
# The pack draws from worlds/<id>/textures (fb_ = the CC0 PBR fallback tree, gen_ = generated), the baked .bin and our own
# lightmap. tools/check_packs.py then verifies every staged pack and the script fails if it finds a source texture.
# MODEL_STORE: the model store (default GS_ART_LIBRARY/models, else ~/art-library/models), as in fc-surf-dm-maps.
# PBR_STORE (a folder of <set>/<tier>/): also bundles the PBR sets each world draws into <id>/pbr-library, where its licence.pbr_store points, for a local
# roam (tools/map_roam.sh --local-packs) before publish. Never set it for a pack that gets published: the store slices deliver the sets.
# GS_PY overrides the interpreter of the converter (default: python3 -I).
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:?usage: stage_packs.sh OUT [id...]}"; shift
CONVERT="${GS_MAP_CONVERT:-$HERE/../gs-map-convert}"
STORE="${MODEL_STORE:-${GS_ART_LIBRARY:-$HOME/art-library}/models}"
IDS=("$@"); EXPLICIT=${#IDS[@]}; [ ${#IDS[@]} -gt 0 ] || mapfile -t IDS < <(cd "$HERE/worlds" && ls)
STAGED=(); NOTFETCHED=()
for id in "${IDS[@]}"; do
    [ -d "$HERE/worlds/$id" ] || { echo "no world for $id, skipped" >&2; continue; }
    # maps/<id> (<id>.json, <id>.bin, provides.json) is the delivered tier and lives on the CDN only: a clone that has not fetched it
    # (fetch-content.sh) would stage a hollow pack. An id named on the command line must be there; a whole-repo run skips the rest.
    if [ ! -f "$HERE/maps/$id/$id.json" ]; then
        [ "$EXPLICIT" -eq 0 ] || { echo "stage_packs: maps/$id is not fetched (run fetch-content.sh), cannot stage $id" >&2; exit 1; }
        NOTFETCHED+=("$id"); continue
    fi
    rm -rf "${OUT:?}/$id"; mkdir -p "$OUT/$id/worlds"
    [ -d "$HERE/maps/$id" ] && (cd "$HERE/maps/$id" && tar cf - --exclude=./textures .) | tar xf - -C "$OUT/$id"
    # The derived licence.json can say "none stated"; the repo's licence.json is the approved credit.
    python3 -I "$HERE/tools/pack_licence.py" "$OUT/$id" "$id" "$HERE"
    ${GS_PY:-python3 -I} "$CONVERT/bsp.py" bundle "$HERE/worlds/$id" --out "$OUT/$id/worlds" --store "$STORE" --strict
    # Bundled models still on a plain colour (stand-in boxes, palette-less props) get the converter's grime texture and box UVs, on the pack copy only.
    ${GS_PY:-python3 -I} "$CONVERT/tools/models/texture_flat.py" "$OUT/$id/worlds" >/dev/null
    [ -z "${PBR_STORE:-}" ] || ${GS_PY:-python3 -I} "$CONVERT/bsp.py" bundle-pbr "$OUT/$id" --store "$PBR_STORE" --strict
    # An `.import` marker names the importing project's .godot cache, absent from a delivered pack: its texture would load null.
    find "$OUT/$id" -name '*.import' -delete
    STAGED+=("$id")
done
[ ${#NOTFETCHED[@]} -eq 0 ] || echo "stage_packs: ${#NOTFETCHED[@]} of ${#IDS[@]} maps not staged, maps/<id> not fetched (fetch-content.sh): ${NOTFETCHED[*]}" >&2
[ ${#STAGED[@]} -eq 0 ] || python3 -I "$HERE/tools/check_packs.py" "$OUT" "${STAGED[@]}"
# A staged manifest whose credit differs from maps.json is a map that was re-credited but never re-imported.
[ ${#STAGED[@]} -eq 0 ] || python3 -I "$HERE/tools/check_credits.py" "$OUT"
# No floating, lifted or off-size prop, and no world left unchecked because its .bin is stale (tools/check_props.py).
[ ${#STAGED[@]} -eq 0 ] || python3 -P "$HERE/tools/check_props.py" "${STAGED[@]}"
# No keyword stand-in (a flat Kenney model) where the model library has a pick, beyond the count held in tools/wants_pick_known.json.
[ ${#STAGED[@]} -eq 0 ] || GS_MAP_CONVERT_PATH="${GS_MAP_CONVERT_PATH:-$CONVERT}" python3 -P "$HERE/tools/check_wants_pick.py" "${STAGED[@]}"
# provides.json is what tools/build_provides.py writes; a hand edit would be overwritten by the next build, so say so first.
