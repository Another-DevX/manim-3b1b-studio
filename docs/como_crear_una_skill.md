# Cómo Crear e Instalar una Skill en Antigravity

Una **Skill** es un paquete modular de instrucciones, buenas prácticas y referencias que enseña al agente un flujo de trabajo completo (en este caso, nuestra pipeline multiagente `manim-3b1b-studio`). Gracias a la **divulgación progresiva** (*progressive disclosure*), el agente solo lee el `name` y la `description` al inicio, y carga el contenido completo únicamente cuando tu petición coincide con la Skill.

---

## 1. Estructura mínima de una Skill

```text
<carpeta-skills>/manim-3b1b-studio/
├── SKILL.md                    # Obligatorio: frontmatter YAML + runbook paso a paso
├── references/                 # Opcional: manuales extensos (solo se leen si hace falta)
│   ├── visual_standards.md
│   └── tools_ecosystem.md
├── scripts/                    # Opcional: scripts ejecutables reutilizables
└── examples/                   # Opcional: escenas o guiones de ejemplo
```

## 2. El archivo `SKILL.md`

Todo `SKILL.md` debe comenzar con un bloque YAML (*frontmatter*) con `name` y `description`:

```yaml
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
```

**Claves para que la Skill funcione bien:**
1. **`name`**: minúsculas con guiones (`manim-3b1b-studio`).
2. **`description`**: es el disparador principal. Describe *qué hace* y *cuándo debe activarse* en tercera persona.
3. **Runbook conciso**: deja en `SKILL.md` los pasos ordenados y los comandos exactos, y mueve tablas largas o listas de trampas a `references/` enlazándolas con rutas relativas (`[references/visual_standards.md](./references/visual_standards.md)`).
4. **Checklist de verificación**: incluye criterios verificables al final (ej. cero solapamientos en `qa_frames/`, sincronización exacta de audio/video).

---

## 3. Dónde instalarla (alcance de proyecto vs. global)

Antigravity descubre Skills automáticamente en dos niveles:

| Alcance | Ruta | Cuándo usarla |
| :--- | :--- | :--- |
| **Proyecto (versionada en Git)** | `<tu-repo>/.agents/skills/<nombre>/SKILL.md` | Para compartir la Skill con tu equipo o guardarla junto al código fuente. |
| **Global (toda tu Mac)** | `~/.gemini/config/skills/<nombre>/SKILL.md` | Para que el agente pueda usar la Skill desde **cualquier** proyecto o carpeta. |

### Cómo instalarla globalmente desde este repositorio
```bash
mkdir -p ~/.gemini/config/skills
cp -R .agents/skills/manim-3b1b-studio ~/.gemini/config/skills/
```

Una vez instalada, basta con pedirle al agente en cualquier conversación nueva:
> *"Usa la skill `manim-3b1b-studio` para producir el Video 2 sobre Holografía y Fluido-Gravedad."*

---

## 4. Cómo evolucionar tu Skill
- Si añades un nuevo módulo (por ejemplo, alineación palabra por palabra con `whispermlx` o música con `mlx-audiocraft`), actualiza el paso correspondiente en `SKILL.md` y vuelve a copiar a `~/.gemini/config/skills/manim-3b1b-studio/`.
- Si descubres una nueva trampa visual en Manim CE o LaTeX, agrégala a `references/visual_standards.md` para que el agente nunca repita ese error en futuros videos.
