#!/bin/zsh
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Uso: zsh scripts/comprimir_demo.sh /caminho/para/video.mov"
  exit 1
fi

INPUT="$1"
OUTPUT="assets/demo/medical_ai_governance_demo.mp4"

mkdir -p assets/demo

ffmpeg -y -i "$INPUT" \
  -vf "scale=1280:-2,fps=24" \
  -c:v libx264 \
  -preset slow \
  -crf 28 \
  -pix_fmt yuv420p \
  -an \
  -movflags +faststart \
  "$OUTPUT"

ls -lh "$OUTPUT"
