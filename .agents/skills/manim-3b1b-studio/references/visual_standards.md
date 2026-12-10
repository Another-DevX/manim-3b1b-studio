# Estándares Visuales 3b1b y Trampas Comunes de Manim CE

## Paleta Dark Physics (`src/style.py`)
| Rol | Hex | Uso |
| :--- | :--- | :--- |
| Fondo | `#0E111A` | Azul medianoche profundo (nunca `#000000`) |
| Geometría / RG | `#58C4DD` / `#8CE0F0` | Mallas, métricas, geodésicas, ondas |
| Cuántica / Campos | `#F4C430` / `#FF9F43` | Estados, paquetes de onda, vértices, énfasis |
| Tensión / Error | `#FF6B6B` | Divergencias, contradicciones, contratérminos |
| Establecido / EFT | `#83C167` | Resultados establecidos, regímenes válidos |
| Especulativo / UV | `#B189C6` | Propuestas de investigación UV, dualidades |

## Presupuesto de Pantalla (16:9, `x ∈ [-7.11, 7.11]`, `y ∈ [-4, 4]`)
- **Zona HUD superior:** `y > 3.1` (badges de estatus y unidades).
- **Lienzo seguro de contenido:** `x ∈ [-6.4, +6.4]`, `y ∈ [-2.75, +2.85]`.
- **Zona reservada para subtítulos:** `y < -3.0` (mantener siempre libre).

## 6 Trampas de Manim CE que SIEMPRE debes evitar
1. **Nunca llames `FadeOut(VGroup(*self.mobjects))`** si usaste `ValueTracker` (es `Mobject`, no `VMobject`). Usa `Group(*[m for m in self.mobjects if isinstance(m, VMobject)])`.
2. **Nunca llames `card.animate.set_opacity(1.0)`** sobre un `VGroup` que contenga un `RoundedRectangle` translúcido: sobreescribe `fill_opacity` a `1.0` y tapa el texto interior. Anima `box.animate.set_fill(opacity=...).set_stroke(opacity=...)` por separado.
3. **Nunca llames `set_opacity()` sobre `ParametricFunction` abiertas** (espirales, ondas): añade relleno interno indeseado. Usa `set_stroke(opacity=...)`.
4. **No mezcles `ThreeDScene` y diagramas 2D complejos en la misma clase**: separa en `EscenaXA_3D(ThreeDScene)` y `EscenaXB_2D(Scene)` para evitar bugs de `add_fixed_in_frame_mobjects` y z-sorting de Cairo.
5. **Rendimiento 3D en Cairo**: evita decenas de `Dot3D`/`Line3D` con `always_redraw`. Usa una sola `Surface(resolution=(24, 24))` + curvas `ParametricFunction` 3D encima (hasta 25× más rápido a 1080p60).
6. **Acentos en `\text{...}` dentro de `MathTex`**: si una palabra acentuada (ej. `parámetros`) se colapsa en dvisvgm, sepárala como `Text("parámetros")` en un `VGroup` al lado del `MathTex`.
