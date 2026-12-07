#!/usr/bin/env python3
"""Trim, loudness-normalize and encode voice-raw/*.wav -> voice/*.mp3.

Run in the workspace box (has ffmpeg). Same filenames the site already loads,
so nothing in index.html changes.

  python3 tools/normalize-voice.py            # all raw wavs
  python3 tools/normalize-voice.py --only l2,ph-b,ok
  python3 tools/normalize-voice.py --out-dir voice --bitrate 64k
"""
import argparse, json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'voice-raw')
OUT = os.path.join(ROOT, 'voice')
MANIFEST = os.path.join(ROOT, 'voice-manifest.json')

# Child-friendly narration: consistent loudness, no long silences, mono 24 kHz.
FILTER = (
    'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,'
    'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.10,areverse,'
    'loudnorm=I=-16:TP=-1.5:LRA=11,'
    'highpass=f=70,alimiter=limit=0.95'
)

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only')
    ap.add_argument('--out-dir', default=OUT)
    ap.add_argument('--bitrate', default='64k')
    args = ap.parse_args()
    keys = set(args.only.split(',')) if args.only else None
    items = json.load(open(MANIFEST, encoding='utf-8'))
    todo = [it for it in items if (keys is None or it['key'] in keys)]
    os.makedirs(args.out_dir, exist_ok=True)
    ok = skipped = bad = 0
    for it in todo:
        key = it['key']
        src = os.path.join(RAW, key + '.wav')
        if not os.path.exists(src):
            print('skip (no raw):', key); skipped += 1; continue
        dst = os.path.join(args.out_dir, key + '.mp3')
        tmp = tempfile.mktemp(suffix='.wav')
        r = run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', src,
                 '-ac', '1', '-ar', '24000', '-af', FILTER, tmp])
        if r.returncode != 0:
            print('FAIL filter:', key, r.stderr.strip()[:200]); bad += 1; continue
        r = run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', tmp,
                 '-ac', '1', '-ar', '24000', '-codec:a', 'libmp3lame', '-b:a', args.bitrate, dst])
        os.unlink(tmp)
        if r.returncode != 0:
            print('FAIL encode:', key, r.stderr.strip()[:200]); bad += 1; continue
        ok += 1
    print('normalized:', ok, 'skipped:', skipped, 'failed:', bad)
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main())
