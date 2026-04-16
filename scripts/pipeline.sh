#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <resource_id> <output_dir>" >&2
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RESOURCE_ID="$1"
OUTPUT_DIR="$2"

python3 "$SCRIPT_DIR/export_jlu_subtitles.py" "$RESOURCE_ID" --output-dir "$OUTPUT_DIR"
