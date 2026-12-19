#!/bin/sh
# Regenerate dashboard/inventory.{json,md} with the read-only inventory
# script from the installed skill-manager. Run on the Muse VM.
set -eu
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$HOME/workspace/custom-skills/local-muse-skill-manager/scripts/inventory.py" \
  --json "$REPO_DIR/dashboard/inventory.json" \
  --md "$REPO_DIR/dashboard/inventory.md"
# Keep the live copy in sync too
cp "$REPO_DIR/dashboard/inventory.json" "$REPO_DIR/dashboard/inventory.md" \
   "$HOME/workspace/skill-manager/"
echo "inventory refreshed: $REPO_DIR/dashboard/"
echo "Next: ask Muse to update the skill panel from dashboard/inventory.json"
