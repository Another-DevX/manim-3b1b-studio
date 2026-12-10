"""Procedural minimalist 3Blue1Brown-inspired ambient soundtrack + soft SFX."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfiltfilt


def _rhodes_note(freq: float, dur: float, sr: int = 44100, vel: float = 0.5) -> np.ndarray:
    """Warm electric-piano / Rhodes-like harmonic note with gentle bell attack."""
    n = int(dur * sr)
    t = np.linspace(0.0, dur, n, endpoint=False)
    # Fundamental + warm 2nd, 3rd, subtle tine 7th
    sig = (
        1.00 * np.sin(2 * np.pi * freq * t) * np.exp(-t * 0.55)
        + 0.32 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t * 1.1)
        + 0.12 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t * 1.8)
        + 0.05 * np.sin(2 * np.pi * 7 * freq * t) * np.exp(-t * 6.5)
    )
    attack = np.minimum(1.0, t / 0.025)
    release = np.minimum(1.0, (dur - t) / 0.25)
    return (sig * attack * release * vel).astype(np.float32)


def _pad_chord(freqs: list[float], dur: float, sr: int = 44100, vel: float = 0.18) -> np.ndarray:
    """Lush slow-breathing sine/detuned pad chord."""
    n = int(dur * sr)
    t = np.linspace(0.0, dur, n, endpoint=False)
    sig = np.zeros(n, dtype=np.float64)
    for f in freqs:
        sig += np.sin(2 * np.pi * f * t)
        sig += 0.45 * np.sin(2 * np.pi * (f * 1.0025) * t)
        sig += 0.45 * np.sin(2 * np.pi * (f * 0.9975) * t)
    sig /= max(1, len(freqs)) * 2.0
    env = np.sin(np.pi * np.clip(t / dur, 0.0, 1.0)) ** 0.8
    return (sig * env * vel).astype(np.float32)


def generate_ambient_bed(total_duration: float, out_wav: Path, sr: int = 44100) -> Path:
    """Generate a calm, contemplative ambient track in D minor / F major (3b1b vibe)."""
    out_wav = Path(out_wav)
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    n_total = int(np.ceil((total_duration + 2.0) * sr))
    left = np.zeros(n_total, dtype=np.float64)
    right = np.zeros(n_total, dtype=np.float64)

    # Contemplative chord progression (Dm9 -> Bbmaj7 -> Fmaj7 -> C6 -> Gm9 -> Dm9 -> Am7 -> Csus4)
    chords = [
        [146.83, 220.00, 261.63, 329.63],  # Dm9
        [116.54, 174.61, 220.00, 293.66],  # Bbmaj7
        [174.61, 220.00, 261.63, 329.63],  # Fmaj7
        [130.81, 196.00, 220.00, 293.66],  # C6/9
        [196.00, 233.08, 293.66, 349.23],  # Gm7
        [146.83, 220.00, 261.63, 349.23],  # Dm7
        [110.00, 164.81, 196.00, 261.63],  # Am7
        [130.81, 174.61, 196.00, 293.66],  # Csus4
    ]
    arpeggio_offsets = [0.0, 1.5, 3.0, 4.5, 6.0]
    chord_dur = 8.0

    t_cursor = 0.0
    idx = 0
    while t_cursor < total_duration:
        freqs = chords[idx % len(chords)]
        start_i = int(t_cursor * sr)
        pad = _pad_chord(freqs, chord_dur + 1.5, sr=sr, vel=0.22)
        end_i = min(n_total, start_i + len(pad))
        left[start_i:end_i] += pad[: end_i - start_i]
        right[start_i:end_i] += pad[: end_i - start_i]

        # Gentle Rhodes arpeggio notes with slight stereo spread
        for k, off in enumerate(arpeggio_offsets):
            note_t = t_cursor + off
            if note_t >= total_duration - 1.5:
                break
            f_note = freqs[k % len(freqs)] * (2.0 if k in (2, 4) else 1.0)
            note = _rhodes_note(f_note, 3.6, sr=sr, vel=0.14)
            ni = int(note_t * sr)
            ne = min(n_total, ni + len(note))
            pan = 0.35 + 0.3 * ((k % 3) / 2.0)  # subtle L/R spread
            left[ni:ne] += note[: ne - ni] * (1.0 - pan * 0.4)
            right[ni:ne] += note[: ne - ni] * (0.6 + pan * 0.4)

        t_cursor += chord_dur
        idx += 1

    # Warm low-pass filter so soundtrack stays strictly behind voice clarity
    sos = butter(4, 1800, btype="low", fs=sr, output="sos")
    left = sosfiltfilt(sos, left)
    right = sosfiltfilt(sos, right)

    # Smooth fade in (2.5s) and fade out (3.5s)
    n_fade_in = min(n_total, int(2.5 * sr))
    n_fade_out = min(n_total, int(3.5 * sr))
    left[:n_fade_in] *= np.linspace(0.0, 1.0, n_fade_in)
    right[:n_fade_in] *= np.linspace(0.0, 1.0, n_fade_in)
    left[-n_fade_out:] *= np.linspace(1.0, 0.0, n_fade_out)
    right[-n_fade_out:] *= np.linspace(1.0, 0.0, n_fade_out)

    stereo = np.stack([left, right], axis=1)
    peak = float(np.max(np.abs(stereo)))
    if peak > 1e-6:
        stereo = stereo * (0.65 / peak)

    sf.write(str(out_wav), stereo.astype(np.float32), sr, subtype="PCM_16")
    return out_wav


if __name__ == "__main__":
    out = generate_ambient_bed(30.0, Path("audio/test_bed.wav"))
    print(f"Generated test ambient bed: {out}")
