#!/usr/bin/env python3
"""Generate narration with edge-tts (Microsoft neural voices) from voice-manifest.json.

Runs in the workspace box (needs edge-tts + ffmpeg). Writes raw 24 kHz mono WAVs to
voice-raw/<key>.wav, then run tools/normalize-voice.py to produce voice/<key>.mp3.

  python3 tools/regen-edge.py --voice ar-EG-SalmaNeural
  python3 tools/regen-edge.py --voice ar-EG-SalmaNeural --only l2,h-0-0,ok
  python3 tools/regen-edge.py --voice ar-EG-SalmaNeural --group harakat --rate -20%
  python3 tools/regen-edge.py --voice ar-EG-SalmaNeural --list-voices ar-EG

Notes:
- rate is applied to every item; sounds can be slowed further with --rate-sounds.
- edge-tts occasionally drops a connection (close code 1000); each item is retried.
"""
import argparse, asyncio, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, 'voice-manifest.json')
RAW = os.path.join(ROOT, 'voice-raw')

SOUND_GROUPS = {'harakat', 'word_letters', 'phonics_sounds'}


def ffmpeg_to_wav(src, dst):
    return subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', src,
                           '-ac', '1', '-ar', '24000', dst], capture_output=True, text=True)


async def synth(edge_tts, text, voice, rate, out_wav, tries=4):
    tmp = out_wav + '.mp3'
    for attempt in range(1, tries + 1):
        try:
            await edge_tts.Communicate(text, voice, rate=rate).save(tmp)
            if os.path.getsize(tmp) > 1000:
                r = ffmpeg_to_wav(tmp, out_wav)
                os.unlink(tmp)
                if r.returncode == 0 and os.path.getsize(out_wav) > 1000:
                    return True, None
                return False, 'ffmpeg failed: ' + r.stderr.strip()[:160]
        except Exception as e:  # noqa: BLE001 - edge-tts raises a variety of transport errors
            err = type(e).__name__
            await asyncio.sleep(2 + attempt * 2)
        else:
            await asyncio.sleep(2)
    if os.path.exists(tmp):
        try:
            os.unlink(tmp)
        except OSError:
            pass
    return False, f'gave up after {tries} attempts'


async def main_async(args, items):
    import edge_tts
    ok = failed = 0
    failures = []
    for i, it in enumerate(items, 1):
        out = os.path.join(RAW, it['key'] + '.wav')
        if os.path.exists(out) and not args.force:
            print(f'[{i}/{len(items)}] {it["key"]} exists, skip')
            continue
        rate = args.rate_sounds if (it['group'] in SOUND_GROUPS and args.rate_sounds) else args.rate
        good, err = await synth(edge_tts, it['text'], args.voice, rate, out)
        if good:
            ok += 1
            print(f'[{i}/{len(items)}] {it["key"]} ok ({rate})')
        else:
            failed += 1
            failures.append((it['key'], err))
            print(f'[{i}/{len(items)}] {it["key"]} FAILED: {err}')
    print(f'done: {ok} ok, {failed} failed')
    for k, e in failures:
        print('  failed:', k, e)
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--voice', help='edge-tts voice name, e.g. ar-EG-SalmaNeural')
    ap.add_argument('--only', help='comma separated manifest keys')
    ap.add_argument('--group', help='manifest group, e.g. harakat')
    ap.add_argument('--rate', default='-15%', help='speaking rate for normal items (default -15%%)')
    ap.add_argument('--rate-sounds', default=None, help='rate for letter/sound items (e.g. -25%%)')
    ap.add_argument('--force', action='store_true', help='overwrite existing raw wavs')
    ap.add_argument('--list-voices', metavar='PREFIX', help='print edge-tts voices starting with this prefix and exit')
    args = ap.parse_args()

    if args.list_voices:
        import edge_tts
        for v in edge_tts.list_voices():
            if v['ShortName'].startswith(args.list_voices):
                print(v['ShortName'], v.get('Gender'), v.get('Locale'))
        return 0

    if not args.voice:
        ap.error('--voice is required (or use --list-voices)')
    os.makedirs(RAW, exist_ok=True)
    items = json.load(open(MANIFEST, encoding='utf-8'))
    if args.only:
        keys = set(args.only.split(','))
        items = [it for it in items if it['key'] in keys]
    if args.group:
        items = [it for it in items if it['group'] == args.group]
    if not items:
        print('nothing selected', file=sys.stderr)
        return 2
    return asyncio.run(main_async(args, items))


if __name__ == '__main__':
    sys.exit(main())
