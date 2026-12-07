#!/usr/bin/env bash
# Transcribe generated clips and print them next to the expected text, so a human
# (or the agent) can spot a wrong pronunciation.
#
# Run in the tools box (needs `tools read`). Writes a report to voice-raw/qa-transcripts.txt
#
#   tools/qa-transcribe.sh                 # 20-item sample across groups
#   tools/qa-transcribe.sh l2 h-0-0 ok     # specific keys
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/voice-raw/qa-transcripts.txt"
mkdir -p "$ROOT/voice-raw"
: > "$OUT"

if [ $# -gt 0 ]; then
  KEYS="$*"
else
  KEYS=$(python3 - "$ROOT/voice-manifest.json" <<'PY'
import json,sys,collections
items=json.load(open(sys.argv[1],encoding='utf-8'))
by=collections.defaultdict(list)
for it in items: by[it['group']].append(it['key'])
picks=[]
for g,keys in by.items():
    picks.extend(keys[:2])
print(' '.join(picks[:20]))
PY
)
fi

for k in $KEYS; do
  f="$ROOT/voice/$k.mp3"
  [ -f "$f" ] || f="$ROOT/voice-raw/$k.wav"
  if [ ! -f "$f" ]; then echo "$k MISSING" | tee -a "$OUT"; continue; fi
  expected=$(python3 - "$ROOT/voice-manifest.json" "$k" <<'PY'
import json,sys
items=json.load(open(sys.argv[1],encoding='utf-8'))
print(next((i['text'] for i in items if i['key']==sys.argv[2]),'?'))
PY
)
  heard=$(tools read --file-path "$f" 2>/dev/null | sed -n '/Transcript:/,$p' | tail -n +2 | tr '\n' ' ' | sed 's/  */ /g')
  [ -z "$heard" ] && heard="(no speech detected)"
  printf '%-10s expected: %s\n%-10s heard   : %s\n\n' "$k" "$expected" "" "$heard" | tee -a "$OUT"
done
echo "report: $OUT"
