#!/usr/bin/env bash
set -euo pipefail

FQBN="${1:-esp32:esp32:esp32}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPOSITORY_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$REPOSITORY_ROOT"
compiled=0

while IFS= read -r -d '' sketch; do
  sketch_dir="$(dirname "$sketch")"
  printf 'Compiling %s for %s\n' "$sketch_dir" "$FQBN"
  arduino-cli compile --fqbn "$FQBN" "$sketch_dir"
  compiled=$((compiled + 1))
done < <(find firmware -type f -name '*.ino' -print0)

if [ "$compiled" -eq 0 ]; then
  printf 'No Arduino sketches found under firmware/.\n' >&2
  exit 1
fi

printf 'Compiled %s maintained sketch(s).\n' "$compiled"
