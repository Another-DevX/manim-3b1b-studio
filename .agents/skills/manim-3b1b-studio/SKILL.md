---
name: manim-3b1b-studio
description: >-
  End-to-end multiagent studio pipeline for producing 3Blue1Brown-style
  educational physics and math videos (1080p60) locally on Apple Silicon using
  Manim CE (2D + 3D), local Qwen3-TTS 1.7B (Aiden voice via mlx-audio),
  procedural ambient soundtrack with speech ducking, synchronized SRT
  subtitles, and multiagent script + motion + visual frame QA review. Use this
  skill whenever the user asks to create, script, animate, or produce a
  3Blue1Brown-style explainer video with Manim and local TTS.
---

# Manim 3b1b Studio — Pipeline Multiagente Local (Apple Silicon)

Runbook completo para producir videos científicos/matemáticos estilo **3Blue1Brown** en **1080p60** con rigor universitario, voz local de estudio y control de calidad visual automático.

---

## Arquitectura de la Pipeline (7 Fases)

1. **Entorno y dependencias (`uv` + Homebrew)**
   - Prerrequisitos macOS: `brew install pkg-config cairo pango ffmpeg` + distribución LaTeX (`xelatex`/`pdflatex`).
   - Proyecto Python 3.12 con `uv`: `uv add manim mlx-audio soundfile scipy`.
   - Nota Apple Silicon: cualquier ejecución de `mlx-audio` requiere acceso a Metal GPU (fuera de sandbox si aplica).

2. **Guion + Storyboard v1 y Crítica Multiagente**
   - Escribe el guion en `scripts/<tema>_guion.md` separando narración oral natural (sin símbolos LaTeX crudos ni anglicismos que tropiecen en TTS) y storyboard visual en Manim CE.
   - Define e invoca dos subagentes críticos en paralelo:
     - **Crítico de Rigor y Pedagogía**: verifica signos, factores, unidades/signatura, distinción epistemológica (establecido vs. especulativo) y oralidad en español.
     - **Director de Motion 3b1b**: verifica geometría viva antes que texto, presupuesto vertical seguro (`y ∈ [-2.75, +2.85]`, dejando `y < -3.0` para subtítulos), match cuts y separación estricta entre `ThreeDScene` y `Scene` 2D.
   - Incorpora todas las correcciones y exporta el JSON de segmentos hablados (`scripts/<tema>_narration.json`).

3. **Síntesis Local de Voz (Qwen3-TTS 1.7B — Aiden vía `mlx-audio`)**
   - Modelo: `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16`
   - Parámetros: `speaker="Aiden"`, `language="Spanish"` (o el idioma solicitado), `instruct` sereno y didáctico.
   - Ejecuta `src/generate_audio_<tema>.py` para generar los `.wav` individuales, `audio/<tema>/timings.json` (duraciones exactas por segmento) y el `.srt` base.

4. **Programación de Escenas Manim CE (2D + 3D) Sincronizadas**
   - Reutiliza `src/style.py` (paleta 3b1b Dark Physics, `PHYSICS_TEX_TEMPLATE`, `SyncMixin`, `make_status_badge`, `make_units_badge`, `make_glow_dot`, `make_light_cone`, `wavy_line`, `wavy_circle`).
   - Cada escena hereda de `(Scene, SyncMixin)` o `(ThreeDScene, SyncMixin)` y consulta `self.seg_dur(seg_id)` + `self.wait_rest(...)` para quedar bloqueada 1:1 con la narración real de Aiden.
   - Consulta [references/visual_standards.md](./references/visual_standards.md) antes de programar para evitar trampas conocidas de Cairo/3D y `set_opacity`.

5. **Pre-render Rápido (`-ql`) e Inspección Visual Multiagente de Fotogramas**
   - Renderiza todas las escenas en baja calidad: `uv run manim -ql --disable_caching src/<modulo>.py <Escenas...>`.
   - Extrae 3 fotogramas clave por escena (22%, 55%, 82%) con `uv run python src/extract_qa_frames.py 480p15`.
   - Invoca subagentes `visual-qa-critic` para inspeccionar directamente los PNGs con `read_file` y reportar solapamientos, recortes, contraste, artefactos LaTeX o relleno accidental de curvas/tarjetas.
   - Corrige todos los fallos y re-verifica los frames afectados antes del render maestro.

6. **Render Maestro `1080p60`**
   - Ejecuta `uv run manim -qh src/<modulo>.py <Escenas...>` (en paralelo por bloques de escenas si hay varias).

7. **Banda Sonora Procedural + Ensamblaje Maestro (`FFmpeg`)**
   - Ejecuta `uv run python src/assemble_video.py 1080p60 1080p60`.
   - Coloca cada segmento de voz en su marca exacta, genera cama ambiental minimalista tipo 3b1b (`src/soundtrack.py`) con *ducking* automático por envolvente de voz (-23 dB bajo habla, -16 dB en pausas), concatena sin pérdida los clips H.264 1080p60 y muxea audio AAC 256k + pista de subtítulos `mov_text` + `.srt` externo.

---

## Verificación de Calidad (Checklist Final)
- [ ] Cero solapamientos en todos los fotogramas de `qa_frames/`.
- [ ] Todas las escenas sincronizadas (`video_dur ≈ audio_target + 0.5–1.2s` de respiración).
- [ ] Pista de voz nítida sin recorte (`peak <= 0.96`), música sutil con ducking.
- [ ] Subtítulos `.srt` verificados y embebidos en el `.mp4`.

Para alternativas modernas (Motion Canvas, ManimGL, `whispermlx` forced alignment, MusicGen/ACE-Step en MLX), consulta [references/tools_ecosystem.md](./references/tools_ecosystem.md).
