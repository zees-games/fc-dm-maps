#!/bin/bash
# Rebuild worlds/<id> through the shared converter; sources go in sources/ (git-ignored).
exec "${GSBSP_PATH:-$(dirname "$0")/../../gs-map-convert}/tools/regen_worlds.sh" "$(dirname "$0")/.." "$@"
