"""Extract representative key frames from rendered Manim scenes for multiagent Visual QA."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QA_DIR = ROOT / "qa_frames"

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


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def extract_frames(quality_dir: str = "480p15", fractions=(0.22, 0.55, 0.82)):
    QA_DIR.mkdir(parents=True, exist_ok=True)
    extracted = []
    for sc, mod in SCENE_FILES.items():
        vid = ROOT / "media" / "videos" / mod / quality_dir / f"{sc}.mp4"
        if not vid.exists():
            print(f"[SKIP] Not found: {vid}")
            continue
        dur = ffprobe_duration(vid)
        for idx, frac in enumerate(fractions, start=1):
            ts = max(0.2, min(dur - 0.3, dur * frac))
            out_png = QA_DIR / f"{sc}_f{idx}.png"
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-ss",
                    f"{ts:.2f}",
                    "-i",
                    str(vid),
                    "-frames:v",
                    "1",
                    str(out_png),
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True,
            )
            extracted.append(str(out_png))
    print(f"[QA] Extracted {len(extracted)} frames to {QA_DIR}")


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "480p15"
    extract_frames(q)
