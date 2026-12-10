"""Master assembly pipeline: sync exact voice segments, mix 3b1b ambient bed with ducking, mux MP4 + SRT."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample_poly

from soundtrack import generate_ambient_bed

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "audio" / "tema1"
TIMINGS_PATH = AUDIO_DIR / "timings.json"
OUT_DIR = ROOT / "output"

SCENE_FILES = {
    "Escena1_Choque": "tema1_part1",
    "Escena2A_QFTCurvo3D": "tema1_part1",
    "Escena2B_Bogoliubov": "tema1_part1",
    "Escena3_Semiclasica": "tema1_part1",
    "Escena4_Graviton": "tema1_part2",
    "Escena5_EFT": "tema1_part2",
    "Escena6_MapaUV": "tema1_part2",
    "Escena7_FronteraCierre": "tema1_part2",
}


def ffprobe_duration(video_path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(video_path),
        ],
        text=True,
    ).strip()
    return float(out)


def format_srt_time(seconds: float) -> str:
    ms_total = int(round(seconds * 1000))
    hours, rem = divmod(ms_total, 3600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def resample_to_44100(audio: np.ndarray, sr: int) -> np.ndarray:
    if audio.ndim > 1:
        audio = audio.mean(axis=1)
    if sr == 44100:
        return audio.astype(np.float32)
    from math import gcd

    g = gcd(44100, sr)
    return resample_poly(audio, 44100 // g, sr // g).astype(np.float32)


def assemble(quality_dir: str = "1080p60", tag: str = "1080p60"):
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    scene_order = timings["scene_order"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    sr = 44100
    video_paths: list[Path] = []
    voice_chunks: list[np.ndarray] = []
    srt_lines: list[str] = []
    srt_idx = 1
    global_cursor = 0.0

    for sc in scene_order:
        mod = SCENE_FILES[sc]
        vid = ROOT / "media" / "videos" / mod / quality_dir / f"{sc}.mp4"
        if not vid.exists():
            raise FileNotFoundError(f"Missing rendered video for {sc}: {vid}")
        vid_dur = ffprobe_duration(vid)
        video_paths.append(vid)

        n_samples = int(round(vid_dur * sr))
        sc_voice = np.zeros(n_samples, dtype=np.float32)

        for seg in timings["scenes"][sc]["segments"]:
            wav_data, wav_sr = sf.read(seg["wav"], dtype="float32")
            wav_data = resample_to_44100(wav_data, wav_sr)
            start_s = float(seg["start_local"])
            start_i = int(round(start_s * sr))
            end_i = min(n_samples, start_i + len(wav_data))
            if end_i > start_i:
                sc_voice[start_i:end_i] += wav_data[: end_i - start_i]

            seg_end_s = min(vid_dur, start_s + len(wav_data) / sr)
            srt_lines.append(
                f"{srt_idx}\n"
                f"{format_srt_time(global_cursor + start_s)} --> {format_srt_time(global_cursor + seg_end_s)}\n"
                f"{seg['text']}\n"
            )
            srt_idx += 1

        voice_chunks.append(sc_voice)
        print(f"[SYNC] {sc}: video={vid_dur:.2f}s (audio target={timings['scenes'][sc]['total_duration']:.2f}s)")
        global_cursor += vid_dur

    full_voice = np.concatenate(voice_chunks)
    total_dur = len(full_voice) / sr
    print(f"[MASTER] Total duration: {total_dur:.2f}s ({total_dur/60:.2f} min)")

    # Write final exact-synced SRT
    srt_out = OUT_DIR / "Tema1_Gravedad_y_Mecanica_Cuantica.srt"
    srt_out.write_text("\n".join(srt_lines), encoding="utf-8")

    # Generate ambient music bed and apply smooth ducking where Aiden speaks
    bed_path = AUDIO_DIR / "ambient_bed.wav"
    generate_ambient_bed(total_dur, bed_path, sr=sr)
    bed, _ = sf.read(str(bed_path), dtype="float32")
    bed = bed[: len(full_voice)]
    if len(bed) < len(full_voice):
        pad = np.zeros((len(full_voice) - len(bed), 2), dtype=np.float32)
        bed = np.vstack([bed, pad])

    # Smooth speech envelope for gentle ducking (-19 dB during speech, -13 dB in pauses)
    env = uniform_filter1d(np.abs(full_voice), size=int(0.6 * sr))
    speech_mask = np.clip(env / 0.04, 0.0, 1.0)
    music_gain = 0.16 * (1.0 - 0.55 * speech_mask)  # ~ -16 dB in pauses, ~ -23 dB under speech

    voice_stereo = np.stack([full_voice, full_voice], axis=1) * 0.92
    mix = voice_stereo + bed * music_gain[:, None]
    peak = float(np.max(np.abs(mix)))
    if peak > 0.96:
        mix = mix * (0.96 / peak)

    mix_wav = AUDIO_DIR / f"master_mix_{tag}.wav"
    sf.write(str(mix_wav), mix.astype(np.float32), sr, subtype="PCM_16")

    # Concatenate Manim MP4 clips losslessly via ffmpeg concat demuxer
    concat_txt = AUDIO_DIR / f"concat_{tag}.txt"
    concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in video_paths), encoding="utf-8")
    raw_video = AUDIO_DIR / f"concat_video_{tag}.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(raw_video)],
        check=True,
    )

    # Mux video + mixed AAC audio + soft Spanish subtitle track
    final_mp4 = OUT_DIR / f"Tema1_Gravedad_y_Mecanica_Cuantica_{tag}.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(raw_video),
            "-i",
            str(mix_wav),
            "-i",
            str(srt_out),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-map",
            "2:0",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "256k",
            "-c:s",
            "mov_text",
            "-metadata:s:s:0",
            "language=spa",
            "-shortest",
            str(final_mp4),
        ],
        check=True,
    )
    print(f"\n[OK] Final video ready: {final_mp4}")
    print(f"[OK] Subtitles ready:   {srt_out}")


if __name__ == "__main__":
    q_dir = sys.argv[1] if len(sys.argv) > 1 else "1080p60"
    tag = sys.argv[2] if len(sys.argv) > 2 else q_dir
    assemble(q_dir, tag)
