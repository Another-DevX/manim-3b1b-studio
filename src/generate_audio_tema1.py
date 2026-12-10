"""Generate all Qwen3-TTS 1.7B (Aiden, Spanish) voiceover segments + SRT for Tema 1."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from tts_engine import synthesize_script

ROOT = Path(__file__).resolve().parent.parent
NARRATION_JSON = ROOT / "scripts" / "tema1_narration.json"
OUT_DIR = ROOT / "audio" / "tema1"


def format_srt_time(seconds: float) -> str:
    ms_total = int(round(seconds * 1000))
    hours, rem = divmod(ms_total, 3600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def build_scene_timings(manifest: list[dict], pad_between: float = 0.45, pad_scene_end: float = 1.0) -> dict:
    """Compute exact per-scene and global timestamps for video/SRT sync."""
    scenes: dict[str, dict] = {}
    global_t = 0.0
    srt_entries = []
    srt_idx = 1

    # Group preserving order
    scene_order: list[str] = []
    by_scene: dict[str, list[dict]] = {}
    for item in manifest:
        sc = item["scene"]
        if sc not in by_scene:
            scene_order.append(sc)
            by_scene[sc] = []
        by_scene[sc].append(item)

    for sc in scene_order:
        local_t = 0.35  # brief breathing lead-in per scene
        scene_start_global = global_t
        segs = []
        for idx, item in enumerate(by_scene[sc]):
            dur = float(item["duration"])
            seg_start_local = local_t
            seg_end_local = local_t + dur
            segs.append(
                {
                    "id": item["id"],
                    "wav": item["wav"],
                    "text": item["text"],
                    "duration": dur,
                    "start_local": round(seg_start_local, 4),
                    "end_local": round(seg_end_local, 4),
                }
            )
            srt_entries.append(
                f"{srt_idx}\n"
                f"{format_srt_time(scene_start_global + seg_start_local)} --> "
                f"{format_srt_time(scene_start_global + seg_end_local)}\n"
                f"{item['text']}\n"
            )
            srt_idx += 1
            local_t = seg_end_local + (pad_between if idx < len(by_scene[sc]) - 1 else pad_scene_end)

        scenes[sc] = {
            "start_global": round(scene_start_global, 4),
            "total_duration": round(local_t, 4),
            "segments": segs,
        }
        global_t += local_t

    return {
        "scene_order": scene_order,
        "total_duration": round(global_t, 4),
        "scenes": scenes,
        "srt": "\n".join(srt_entries),
    }


def main():
    force = "--force" in sys.argv
    segments = json.loads(NARRATION_JSON.read_text(encoding="utf-8"))
    res = synthesize_script(segments, OUT_DIR, force=force)
    timings = build_scene_timings(res["segments"])

    (OUT_DIR / "timings.json").write_text(
        json.dumps(
            {k: v for k, v in timings.items() if k != "srt"},
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    (OUT_DIR / "tema1_subtitles.srt").write_text(timings["srt"], encoding="utf-8")
    print(f"\n[DONE] Total video duration: {timings['total_duration']:.2f}s ({timings['total_duration']/60:.2f} min)")
    for sc in timings["scene_order"]:
        print(f"  - {sc}: {timings['scenes'][sc]['total_duration']:.2f}s")


if __name__ == "__main__":
    main()
