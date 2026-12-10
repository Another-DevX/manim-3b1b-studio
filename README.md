# Manim 3b1b Studio — Pipeline Multiagente de Videos Científicos (Apple Silicon)

Pipeline local y reproducible para producir videos educativos de física teórica y matemáticas estilo **3Blue1Brown** en **1080p60**, combinando:

- **Manim Community Edition (2D + 3D)** con tipografía LaTeX y paleta *Dark Physics*.
- **Voz local de estudio en Apple Silicon:** `Qwen3-TTS 1.7B` (voz **Aiden** en español vía `mlx-audio` sobre Metal GPU, 100% local y sin APIs de pago).
- **Banda sonora minimalista procedural** en Python (`src/soundtrack.py`) con *ducking* automático por envolvente de voz.
- **Subtítulos `.srt` sincronizados** automáticamente a la duración real de cada escena renderizada.
- **Control de calidad multiagente:** crítica automática de rigor físico-matemático, dirección de motion 3b1b e **inspección visual real de fotogramas PNG** antes del render final en 1080p60.

---

## Estructura del Repositorio

```text
manim-3b1b-studio/
├── .agents/skills/manim-3b1b-studio/   # Skill instalable de Antigravity (SKILL.md + references/)
├── docs/
│   ├── como_crear_una_skill.md         # Guía paso a paso de cómo crear e instalar Skills
│   └── herramientas_y_alternativas.md  # Comparativa de herramientas y mejoras futuras
├── scripts/                            # Guiones, narraciones JSON y bocetos de la serie
├── src/
│   ├── style.py                        # Paleta 3b1b, helpers geométricos, LaTeX y SyncMixin
│   ├── tts_engine.py                   # Wrapper local de Qwen3-TTS 1.7B (mlx-audio)
│   ├── generate_audio_tema1.py         # Síntesis de segmentos + timings.json + SRT
│   ├── soundtrack.py                   # Cama ambiental minimalista estilo 3b1b
│   ├── extract_qa_frames.py            # Extracción de fotogramas clave para QA visual
│   ├── assemble_video.py               # Mezcla con ducking + concatenación + mux MP4/SRT
│   ├── tema1_part1.py                  # Escenas 1, 2A (3D), 2B (2D) y 3
│   └── tema1_part2.py                  # Escenas 4, 5, 6 y 7
├── pyproject.toml
└── README.md
```

---

## Inicio Rápido (macOS Apple Silicon)

### 1. Prerrequisitos del sistema
```bash
brew install pkg-config cairo pango ffmpeg
# Asegúrate de tener una distribución LaTeX instalada (ej. BasicTeX / MacTeX)
```

### 2. Instalar dependencias Python con `uv`
```bash
uv sync
```

### 3. Generar la narración local (Qwen3-TTS 1.7B — Aiden)
```bash
uv run python src/generate_audio_tema1.py
```
Esto genera los `.wav` individuales en `audio/tema1/`, el archivo de tiempos exactos `audio/tema1/timings.json` y los subtítulos base.

### 4. Pre-render rápido + QA visual de fotogramas
```bash
uv run manim -ql --disable_caching src/tema1_part1.py Escena1_Choque Escena2A_QFTCurvo3D Escena2B_Bogoliubov Escena3_Semiclasica
uv run manim -ql --disable_caching src/tema1_part2.py Escena4_Graviton Escena5_EFT Escena6_MapaUV Escena7_FronteraCierre
uv run python src/extract_qa_frames.py 480p15
```
Inspecciona los PNG en `qa_frames/` (o pásalos a tu agente `visual-qa-critic`) para corregir cualquier solapamiento o contraste antes del render final.

### 5. Render maestro en 1080p60 y montaje final
```bash
uv run manim -qh src/tema1_part1.py Escena1_Choque Escena2A_QFTCurvo3D Escena2B_Bogoliubov Escena3_Semiclasica
uv run manim -qh src/tema1_part2.py Escena4_Graviton Escena5_EFT Escena6_MapaUV Escena7_FronteraCierre
uv run python src/assemble_video.py 1080p60 1080p60
```
El video maestro quedará en `output/Tema1_Gravedad_y_Mecanica_Cuantica_1080p60.mp4` junto con su `.srt`.

---

## Skill Instalada (`manim-3b1b-studio`)

Este repositorio ya incluye la Skill lista para Antigravity en `.agents/skills/manim-3b1b-studio/SKILL.md` (y también puede instalarse globalmente en `~/.gemini/config/skills/manim-3b1b-studio/`).

- Lee la guía completa de creación y personalización en [`docs/como_crear_una_skill.md`](./docs/como_crear_una_skill.md).
- Explora herramientas y alternativas modernas (Motion Canvas, ManimGL, `whispermlx`, MusicGen/ACE-Step en MLX, Blender) en [`docs/herramientas_y_alternativas.md`](./docs/herramientas_y_alternativas.md).
