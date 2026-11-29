"""90'lar havasinda, hicaz esintili, telifsiz prosedurel fon muzigi (81 sn, 48 kHz stereo)."""
import sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter

SR = 48000
DUR = 81.5
BPM = 96
BEAT = 60 / BPM
BAR = 4 * BEAT
N = int(SR * DUR)
rng = np.random.default_rng(1996)
L = np.zeros(N); R = np.zeros(N)


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def lp(x, fc, order=2):
    b, a = butter(order, fc / (SR / 2))
    return lfilter(b, a, x)


def hp(x, fc, order=2):
    b, a = butter(order, fc / (SR / 2), 'high')
    return lfilter(b, a, x)


def add(sig, t0, gl=1.0, gr=1.0):
    i = int(t0 * SR)
    if i >= N:
        return
    sig = sig[: N - i]
    L[i:i + len(sig)] += sig * gl
    R[i:i + len(sig)] += sig * gr


def env(n, a, d):
    e = np.ones(n)
    na, nd = int(a * SR), int(d * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nd: e[-nd:] *= np.linspace(1, 0, nd)
    return e


def saw(f, t):
    return 2 * ((f * t) % 1) - 1


# D hicaz: D Eb F# G A Bb C
# Akorlar (her biri 2 olcu): Dm, Gm, C, D(hicaz)
PROG = [
    [50, 53, 57, 62],      # Dm
    [55, 58, 62, 67],      # Gm
    [48, 52, 55, 60],      # C
    [50, 54, 57, 63],      # D (F#, Eb renk)
]
ROOT = [38, 43, 36, 38]

bars = int(DUR / BAR) + 1

# Pad: detune'li testereler, alcak geciren filtre, yumusak atak
for b in range(0, bars, 2):
    ch = PROG[(b // 2) % 4]
    t0 = b * BAR
    n = int(2 * BAR * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for m in ch:
        for det in (-0.12, 0.0, 0.11):
            s += saw(hz(m + det), t)
    s = lp(s, 1400) * env(n, 0.6, 0.6) * 0.035
    wob = 1 + 0.003 * np.sin(2 * np.pi * 0.7 * t)  # kaset titremesi hissi
    add(s * wob, t0, 0.9, 1.0)

# Bas
for b in range(bars):
    r = ROOT[(b // 2) % 4]
    for k, (off, m) in enumerate([(0, r), (1.5, r), (2, r + 7), (3, r + 12)]):
        n = int(0.42 * SR)
        t = np.arange(n) / SR
        s = np.sin(2 * np.pi * hz(m) * t) + 0.3 * np.sin(4 * np.pi * hz(m) * t)
        add(s * env(n, 0.005, 0.25) * 0.16, b * BAR + off * BEAT)

# Davul (ilk 2 olcu yok: beyaz isik acilisi)
for b in range(2, bars):
    for beat in range(4):
        t0 = b * BAR + beat * BEAT
        if beat in (0, 2):
            n = int(0.3 * SR); t = np.arange(n) / SR
            f = 110 * np.exp(-t * 18) + 45
            add(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.45, t0)
        if beat in (1, 3):
            n = int(0.25 * SR); t = np.arange(n) / SR
            s = hp(rng.standard_normal(n), 900) * np.exp(-t * 16) * 0.12
            s += np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25) * 0.12
            add(s, t0, 1.0, 0.9)
        for half in (0, 0.5):
            n = int(0.06 * SR); t = np.arange(n) / SR
            s = hp(rng.standard_normal(n), 7000) * np.exp(-t * 60) * 0.05
            add(s, t0 + half * BEAT, 0.8, 1.0)

# Darbuka esintili kucuk vuruslar (her 4 olcude bir)
for b in range(3, bars, 4):
    for off in (2.5, 2.75, 3.5):
        n = int(0.15 * SR); t = np.arange(n) / SR
        s = np.sin(2 * np.pi * 320 * t) * np.exp(-t * 30) * 0.1
        add(s, b * BAR + off * BEAT, 1.0, 0.7)

# Hicaz melodi (pluck), 8. olcuden itibaren, ara ara
SCALE = [62, 63, 66, 67, 69, 70, 72, 74]
motifs = [
    [(0, 4), (1, 3), (1.5, 2), (2, 1), (3, 2)],
    [(0, 2), (0.5, 1), (1, 2), (2, 4), (3, 3)],
    [(0, 5), (1, 4), (2, 3), (2.5, 2), (3, 1)],
    [(0, 0), (1, 1), (1.5, 2), (2, 3), (3, 4)],
]
for b in range(6, bars - 2):
    if (b // 2) % 2:
        continue
    for off, deg in motifs[b % 4]:
        m = SCALE[deg] + (0 if (b // 8) % 2 == 0 else 12)
        n = int(0.6 * SR); t = np.arange(n) / SR
        f = hz(m)
        s = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) + 0.15 * np.sin(6 * np.pi * f * t))
        s *= np.exp(-t * 5) * env(n, 0.004, 0.05) * 0.08
        add(s, b * BAR + off * BEAT, 0.75, 1.0)
        # basit eko
        add(s * 0.35, b * BAR + off * BEAT + 0.75 * BEAT, 1.0, 0.6)

mix = np.stack([L, R], 1)
mix = lp(mix.T, 9000).T  # kaset sicakligi
mix += rng.standard_normal(mix.shape) * 0.002  # hafif tiss
# Genel giris/cikis
fi, fo = int(2.5 * SR), int(3.0 * SR)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix /= np.max(np.abs(mix)) * 1.12
wavfile.write(sys.argv[1], SR, (mix * 32767).astype(np.int16))
print('ok', DUR)
