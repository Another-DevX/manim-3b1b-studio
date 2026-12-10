# Ecosistema de Herramientas y Alternativas para Producción 3b1b (2025–2026)

## 1. Motores de Animación Programática
- **Manim Community Edition (Manim CE)** *(actual en esta pipeline)*: estándar abierto para matemáticas/física con LaTeX nativo, control exacto de coordenadas y gran comunidad.
- **ManimGL**: el motor original de Grant Sanderson (3Blue1Brown). Usa OpenGL moderno con vista previa interactiva en tiempo real, ideal para escenas 3D densas, aunque con documentación menos uniforme que Manim CE.
- **Motion Canvas (TypeScript)**: la mejor alternativa web a Manim. Ofrece **editor visual en navegador con línea de tiempo en vivo** para sincronizar animaciones vectoriales, código y diagramas sin el ciclo ciego "editar -> renderizar -> ver".
- **Remotion / Revideo (React / TypeScript)**: ideal para infraestructura programática, infografías de datos, UI/dashboards y render automatizado en la nube (Revideo es 100% MIT).
- **Blender + Geometry Nodes / `manim-blender`**: para dar el salto a iluminación física real (Cycles/EEVEE), superficies relativistas 3D fotorrealistas, agujeros negros con raytracing o cámaras cinematográficas.

## 2. Sincronización de Voz a Nivel de Palabra
- **`manim-voiceover`**: librería oficial de comunidad para vincular bloques `with self.voiceover(text=...)` directamente con animaciones Manim.
- **`whispermlx` (puerto nativo Apple Silicon de WhisperX)** y **`Qwen3-ForcedAligner` (`mlx-audio`)**: permiten obtener **timestamps exactos palabra por palabra** localmente en Metal GPU. Con eso puedes disparar `Indicate(eq[3])` exactamente en el milisegundo en que Aiden pronuncia "constante de Planck", en lugar de solo alinear por oración.

## 3. Voz Local, Música y SFX en Apple Silicon (MLX)
- **TTS Local**:
  - `Qwen3-TTS 1.7B CustomVoice` (`mlx-audio`): excelente naturalidad multilingüe en español con control por `instruct`.
  - Alternativas a explorar en MLX: **Kokoro-82M** (ultraligero), **F5-TTS** / **Chatterbox** (clonación de voz propia con 10 segundos de audio).
- **Música Ambiental Generativa Local (sin copyright)**:
  - **`mlx-audiocraft` / `musicgen-mlx`**: ejecuta Meta MusicGen localmente en GPU Apple Silicon.
  - **ACE-Step (MLX)**: generación musical de difusión en estéreo 48 kHz de alta fidelidad.
- **Efectos de Sonido (SFX / Foley) Locales**:
  - **AudioGen (`mlx-audiocraft`)**: genera swooshes, chimes sutiles y transiciones por texto.
  - **HunyuanVideo-Foley (`mlx-audio`)**: genera SFX sincronizados leyendo directamente el video renderizado.
