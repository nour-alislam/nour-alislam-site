#!/usr/bin/env python3
"""Check every manifest item has an mp3 with a plausible duration."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(ROOT, 'voice-manifest.json'), encoding='utf-8'))
missing, short, long_, ok = [], [], [], 0
for it in items:
    p = os.path.join(ROOT, 'voice', it['key'] + '.mp3')
    if not os.path.exists(p):
        missing.append(it['key']); continue
    d = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],
                       capture_output=True, text=True).stdout.strip()
    try: dur = float(d)
    except ValueError: short.append(it['key']); continue
    floor = 0.10 if it['group'] in ('harakat','word_letters','phonics_sounds') else 0.25
    if dur < floor: short.append(it['key'])
    elif dur > 15: long_.append(it['key'])
    else: ok += 1
print(f'ok {ok} / {len(items)}')
if missing: print('MISSING', len(missing), missing[:20])
if short:   print('TOO SHORT', len(short), short[:20])
if long_:   print('TOO LONG', len(long_), long_[:20])
sys.exit(0 if not (missing or short) else 1)
