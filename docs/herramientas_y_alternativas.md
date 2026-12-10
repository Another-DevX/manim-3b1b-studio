# Herramientas y Alternativas para Elevar la Producción de Videos Científicos (2025–2026)

Nuestra pipeline actual (**Manim CE + Qwen3-TTS 1.7B MLX + FFmpeg + QA multiagente**) ya produce resultados de nivel 1080p60 listos para publicar. Sin embargo, el ecosistema open-source —especialmente en **Apple Silicon (MLX)**— ofrece complementos y alternativas muy potentes para llevar cada capa al siguiente nivel.

---

## 1. Motores de Animación y Render

| Herramienta | Lenguaje | Fortaleza principal | Cuándo elegirla |
| :--- | :--- | :--- | :--- |
| **Manim CE** *(actual)* | Python | LaTeX nativo, precisión geométrica, comunidad enorme | Física teórica, cálculo, ecuaciones y diagramas rigurosos. |
| **ManimGL** | Python + OpenGL | Motor original de 3Blue1Brown, vista previa interactiva en vivo y 3D muy fluido | Escenas 3D complejas (AdS, variedades curvas) con iteración rápida. |
| **Motion Canvas** | TypeScript | **Editor visual en el navegador** con timeline en vivo y audio sincronizado | Explicaciones técnicas, algoritmos, código, diagramas vectoriales limpios. |
| **Remotion / Revideo** | React / TS | Componentes web, CSS, infografías dinámicas (Revideo es 100% MIT) | Series automatizadas basadas en datos o mezcla de UI + video. |
| **Blender + Geometry Nodes / `manim-blender`** | Python + 3D | Raytracing real (Cycles/EEVEE), iluminación cinematográfica, shaders físicos | Planos héroe 3D (curvatura gravitacional fotorrealista, horizontes, fluidos). |

---

## 2. Sincronización a Nivel de Palabra (*Word-Level Alignment*)

Actualmente sincronizamos las animaciones por **oración/segmento** (`timings.json`). El salto cualitativo más grande para el ritmo 3b1b es alinear **palabra por palabra**:

- **`whispermlx`** (puerto nativo Apple Silicon de **WhisperX**): corre sobre Metal GPU con `mlx-whisper` + `wav2vec2` y entrega timestamps exactos de cada palabra.
- **`Qwen3-ForcedAligner`** (disponible en el ecosistema `mlx-audio`): alinea directamente el guion escrito con el `.wav` de Aiden con precisión de milisegundos.
- **`manim-voiceover`**: permite escribir bloques `with self.voiceover(text=...)` integrados en Manim CE (se puede conectar con un servicio custom que llame a nuestro `tts_engine.py`).

**Impacto real:** cuando Aiden pronuncia *"constante de Planck"* o *"coeficientes beta"*, un `Indicate()` o `Circumscribe()` se dispara exactamente en esa palabra, como en los videos originales de Grant Sanderson.

---

## 3. Audio, Música y SFX Locales en Apple Silicon (MLX)

| Capa | Herramienta Local (MLX) | Mejora frente a la versión actual |
| :--- | :--- | :--- |
| **Música ambiental** | `mlx-audiocraft` (**MusicGen**) o **ACE-Step (MLX)** | Genera pistas estéreo 48 kHz estilo piano minimalista / cinematográfico (tipo Vincent Rubinetti) guiadas por prompt de texto. |
| **SFX y transiciones** | **AudioGen** (`mlx-audiocraft`) o **HunyuanVideo-Foley** (`mlx-audio`) | Añade *swooshes* sutiles al transformar ecuaciones, clicks suaves al aparecer nodos o sonido de enfoque al cambiar de escena. |
| **Voz y clonación** | **Qwen3-TTS 1.7B** *(actual)*, **F5-TTS**, **Chatterbox**, **Kokoro-82M** | Qwen3-TTS es excelente en español; F5-TTS o Chatterbox permiten clonar tu propia voz con 10–15 s de grabación limpia. |

---

## 4. Próximas Mejoras Recomendadas para esta Pipeline (en orden de impacto)

1. **Integrar `Qwen3-ForcedAligner` / `whispermlx`** en `src/generate_audio_*.py` para exportar timestamps por palabra y habilitar micro-triggers de énfasis en Manim.
2. **Añadir micro-SFX procedurales o vía AudioGen** en `src/assemble_video.py` (un *chime* muy tenue en cada cambio de escena y en los momentos "aha!").
3. **Probar `ManimGL` o `Blender` para planos 3D héroe** (especialmente útiles para el **Video 2: AdS/CFT y Fluido-Gravedad**, donde un cilindro hiperbólico de AdS y un flujo de Navier-Stokes en la frontera lucirán espectaculares).
4. **Subtítulos estilizados opcionales** (quemados con tipografía semitransparente minimalista o pista soft `mov_text` como la actual) para redes o estudio.
