"""Local studio-quality Spanish TTS using Qwen3-TTS 1.7B (Aiden) via mlx-audio."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Sequence

import numpy as np
import soundfile as sf

MODEL_ID = "mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16"
DEFAULT_SPEAKER = "Aiden"
DEFAULT_LANGUAGE = "Spanish"
DEFAULT_INSTRUCT = (
    "Voz clara, serena, didáctica y rigurosa, con el ritmo pausado y elegante "
    "de un narrador de divulgación matemática y física de nivel universitario."
)

_MODEL_CACHE = None


def get_model(model_id: str = MODEL_ID):
    global _MODEL_CACHE
    if _MODEL_CACHE is None:
        from mlx_audio.tts.utils import load_model

        print(f"[TTS] Loading {model_id}...")
        _MODEL_CACHE = load_model(model_id)
    return _MODEL_CACHE


def normalize_audio(audio: np.ndarray, target_peak: float = 0.88) -> np.ndarray:
    audio = np.asarray(audio, dtype=np.float32)
    peak = float(np.max(np.abs(audio))) if audio.size else 0.0
    if peak > 1e-6:
        audio = audio * (target_peak / peak)
    return audio


def synthesize_line(
    text: str,
    out_wav: Path,
    *,
    speaker: str = DEFAULT_SPEAKER,
    language: str = DEFAULT_LANGUAGE,
    instruct: str = DEFAULT_INSTRUCT,
    model_id: str = MODEL_ID,
    force: bool = False,
) -> float:
    """Synthesize a single narration line to WAV and return duration in seconds."""
    out_wav = Path(out_wav)
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    if out_wav.exists() and not force:
        info = sf.info(str(out_wav))
        return float(info.duration)

    model = get_model(model_id)
    results = list(
        model.generate_custom_voice(
            text=text,
            speaker=speaker,
            language=language,
            instruct=instruct,
        )
    )
    chunks = [np.asarray(r.audio, dtype=np.float32).squeeze() for r in results]
    audio = np.concatenate(chunks) if len(chunks) > 1 else chunks[0]
    sr = int(results[0].sample_rate)
    audio = normalize_audio(audio)
    sf.write(str(out_wav), audio, sr, subtype="PCM_16")
    return float(len(audio) / sr)


def synthesize_script(
    segments: Sequence[dict],
    out_dir: Path,
    *,
    speaker: str = DEFAULT_SPEAKER,
    language: str = DEFAULT_LANGUAGE,
    instruct: str = DEFAULT_INSTRUCT,
    force: bool = False,
) -> dict:
    """Synthesize a list of {id, scene, text} segments and write manifest.json."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = []
    for seg in segments:
        seg_id = seg["id"]
        wav_path = out_dir / f"{seg_id}.wav"
        dur = synthesize_line(
            seg["text"],
            wav_path,
            speaker=speaker,
            language=language,
            instruct=seg.get("instruct", instruct),
            force=force,
        )
        print(f"[TTS] {seg_id}: {dur:.2f}s -> {wav_path.name}")
        manifest.append(
            {
                "id": seg_id,
                "scene": seg["scene"],
                "text": seg["text"],
                "wav": str(wav_path),
                "duration": round(dur, 4),
            }
        )

    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    return {"manifest": str(manifest_path), "segments": manifest}


if __name__ == "__main__":
    import sys

    test_out = Path("audio/smoke_test_aiden.wav")
    text = (
        "Durante más de un siglo, la física fundamental ha descansado sobre dos "
        "pilares extraordinarios: la relatividad general y la mecánica cuántica."
    )
    dur = synthesize_line(text, test_out, force="--force" in sys.argv)
    print(f"Smoke test OK: {test_out} ({dur:.2f}s)")
