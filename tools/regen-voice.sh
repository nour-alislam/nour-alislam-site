#!/usr/bin/env bash
# Regenerate the nursery site's narration with Gemini TTS via `tools speak`.
# Run this in the tools box (the box that has the `tools` CLI).
#
# Usage:
#   tools/regen-voice.sh --voice Gacrux                 # all items
#   tools/regen-voice.sh --voice Gacrux --only l2,ph-b,ok
#   tools/regen-voice.sh --voice Gacrux --group harakat
#
# It writes raw WAVs to voice-raw/<key>.wav. Then run tools/normalize-voice.py
# (workspace box) to trim/loudness-normalize and write voice/<key>.mp3.
#
# If `tools speak` flags differ from the defaults below, override with:
#   SPEAK_CMD='tools speak --text {text} --style {style} --voice {voice} --out {out}' ...
set -uo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MANIFEST="$ROOT/voice-manifest.json"
RAW="$ROOT/voice-raw"
mkdir -p "$RAW"

VOICE=""; ONLY=""; GROUP=""; DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --voice) VOICE="$2"; shift 2;;
    --only)  ONLY="$2"; shift 2;;
    --group) GROUP="$2"; shift 2;;
    --dry-run) DRY=1; shift;;
    *) echo "unknown arg: $1" >&2; exit 2;;
  esac
done
[ -z "$VOICE" ] && { echo "need --voice NAME" >&2; exit 2; }

SPEAK_CMD="${SPEAK_CMD:-tools speak --text {text} --style {style} --voice {voice} --out {out}}"

python3 - "$MANIFEST" "$ONLY" "$GROUP" <<'PY' > /tmp/voice-plan.tsv
import json,sys
manifest,only,group=sys.argv[1],sys.argv[2],sys.argv[3]
items=json.load(open(manifest))
keys=set(only.split(',')) if only else None
for it in items:
    if keys is not None and it['key'] not in keys: continue
    if group and it['group']!=group: continue
    print('\t'.join([it['key'],it['lang'],it['text'],it['style']]))
PY

total=$(wc -l < /tmp/voice-plan.tsv); n=0; fail=0
while IFS=$'\t' read -r key lang text style; do
  n=$((n+1)); out="$RAW/$key.wav"
  if [ -s "$out" ]; then echo "[$n/$total] $key exists, skip"; continue; fi
  cmd="${SPEAK_CMD//\{text\}/$text}"; cmd="${cmd//\{style\}/$style}"
  cmd="${cmd//\{voice\}/$VOICE}"; cmd="${cmd//\{out\}/$out}"
  if [ "$DRY" = "1" ]; then echo "[$n/$total] $key <- $text"; continue; fi
  if eval "$cmd" >/dev/null 2>>"$RAW/speak-errors.log"; then
    if [ -s "$out" ]; then echo "[$n/$total] $key ok"; else echo "[$n/$total] $key FAILED (no output)"; fail=$((fail+1)); fi
  else
    echo "[$n/$total] $key FAILED (speak error, see voice-raw/speak-errors.log)"; fail=$((fail+1))
  fi
done < /tmp/voice-plan.tsv
echo "done: $n planned, $fail failed"
