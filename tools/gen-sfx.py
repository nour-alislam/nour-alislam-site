#!/usr/bin/env python3
# Own sound kit for the nursery site. Warm marimba / soft bell family, no samples.
import os, numpy as np, wave

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'audio', 'sfx')
os.makedirs(OUT, exist_ok=True)

def env(n, a=0.006, d=0.5, sustain=0.0, r=0.02):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    at = np.clip(t / max(a, 1e-4), 0, 1)
    rt = np.clip((n / SR - t) / max(r, 1e-4), 0, 1)
    return e * at * rt

def note(freq, dur, amp=0.5, harm=(1.0, 0.25, 0.08), d=None, detune=0.0):
    n = int(SR * dur)
    t = np.arange(n) / SR
    sig = np.zeros(n)
    for i, h in enumerate(harm, start=1):
        f = freq * i * (1 + detune * (i - 1))
        sig += h * np.sin(2 * np.pi * f * t)
    sig /= sum(harm)
    return amp * sig * env(n, d=d if d else max(dur * 0.55, 0.05))

def bell(freq, dur=0.9, amp=0.45):
    n = int(SR * dur)
    t = np.arange(n) / SR
    sig = (np.sin(2 * np.pi * freq * t) * 0.7
           + np.sin(2 * np.pi * freq * 2.01 * t) * 0.2
           + np.sin(2 * np.pi * freq * 3.02 * t) * 0.07)
    e = np.exp(-t / (dur * 0.32)) * np.clip(t / 0.004, 0, 1)
    return amp * sig * e

def mix(total, parts):
    out = np.zeros(int(SR * total))
    for sig, at in parts:
        i = int(SR * at)
        j = min(len(out), i + len(sig))
        out[i:j] += sig[:j - i]
    return out

def save(name, sig, peak=0.72):
    m = np.max(np.abs(sig)) or 1.0
    sig = sig / m * peak
    # 3ms fade edges
    f = int(SR * 0.003)
    sig[:f] *= np.linspace(0, 1, f)
    sig[-f:] *= np.linspace(1, 0, f)
    pcm = (sig * 32767).astype('<i2')
    w = wave.open(os.path.join('/tmp', name + '.wav'), 'wb')
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    os.system("ffmpeg -y -loglevel error -i /tmp/%s.wav -codec:a libmp3lame -b:a 96k %s/%s.mp3" % (name, OUT, name))
    print(name, round(len(sig) / SR, 2), 's')

# 1. tap: tiny soft wooden pop
t = np.arange(int(SR * 0.09)) / SR
tap = (np.sin(2 * np.pi * 880 * t) * 0.6 + np.sin(2 * np.pi * 1320 * t) * 0.25) * np.exp(-t / 0.018)
save('tap', tap, 0.5)

# 2. ok: three rising marimba notes (C5 E5 G5)
save('ok', mix(0.62, [(note(523.25, 0.42, 0.55), 0.0),
                      (note(659.25, 0.42, 0.5), 0.085),
                      (note(783.99, 0.5, 0.55), 0.17)]))

# 3. bad: two soft low notes (A3 then F3), gentle
save('bad', mix(0.5, [(note(220.0, 0.3, 0.5, harm=(1.0, 0.2)), 0.0),
                      (note(174.61, 0.36, 0.5, harm=(1.0, 0.2)), 0.13)]), 0.5)

# 4. star: quick sparkle of bells
save('star', mix(0.55, [(bell(1567.98, 0.5, 0.4), 0.0),
                        (bell(1975.53, 0.5, 0.35), 0.05),
                        (bell(2349.32, 0.55, 0.32), 0.1),
                        (bell(3135.96, 0.6, 0.28), 0.15)]))

# 5. win: little fanfare (C5 E5 G5 C6 G6)
save('win', mix(1.15, [(note(523.25, 0.5, 0.5), 0.0),
                       (note(659.25, 0.5, 0.48), 0.11),
                       (note(783.99, 0.55, 0.5), 0.22),
                       (note(1046.5, 0.7, 0.52), 0.33),
                       (bell(1567.98, 0.8, 0.3), 0.45)]))

# 6. open: soft upward whoosh + light chime
n = int(SR * 0.34)
tt = np.arange(n) / SR
f = 300 + (900 - 300) * (tt / 0.34) ** 1.6
phase = 2 * np.pi * np.cumsum(f) / SR
whoosh = np.sin(phase) * np.exp(-tt / 0.16) * np.clip(tt / 0.05, 0, 1) * 0.35
save('open', mix(0.5, [(whoosh, 0.0), (bell(1046.5, 0.4, 0.22), 0.06)]), 0.45)
