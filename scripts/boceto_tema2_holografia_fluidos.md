# Boceto para Revisión — Video 2: Holografía, AdS/CFT y Correspondencia Fluido-Gravedad
**Estado:** Boceto completo (guion + storyboard visual + hilo matemático) listo para tu revisión antes de producir en 1080p.
**Duración estimada:** ~7 min (6 escenas)
**Estilo:** 3Blue1Brown (Manim CE 2D + 3D), Voz Aiden (Qwen3-TTS 1.7B español)
**Artículos eje:**
- Maldacena (1997), *The Large N Limit of Superconformal Field Theories and Supergravity*
- Bhattacharyya, Hubeny, Minwalla & Rangamani (2007), *Nonlinear Fluid Dynamics from Gravity*
- Bredberg, Keeler, Lysov & Strominger (2011), *From Navier-Stokes to Einstein*

---

## Arquitectura Narrativa (6 Escenas)

### Escena 1 — La Paradoja Dimensional: ¿Cómo cabe un volumen en su frontera? (~55 s)
- **Idea física:** Principio holográfico ('t Hooft, Susskind): los grados de libertad máximos en una región gravitacional escalan con el área $A/(4G\hbar)$ y no con el volumen $V$.
- **Visual Manim 3D:** Cubo 3D de celdas de Planck cuyo interior se "proyecta" hacia las caras de la frontera en haces de luz cian, mostrando $S_{\max} \propto \text{Área}$ frente a $S_{\text{QFT}} \propto \text{Volumen}$.
- **Gancho:** ¿Cómo puede una teoría de gravedad en $d+1$ dimensiones contener exactamente la misma física que una teoría sin gravedad en $d$ dimensiones?

### Escena 2 — Geometría del Espacio Anti-de Sitter ($\text{AdS}_{d+1}$) (~70 s)
- **Idea matemática:** Hiperboloide embebido en $\mathbb{R}^{2,d}$, coordenadas de Poincaré:
  $$ds^2 = \frac{L^2}{z^2}\left(-dt^2 + d\vec{x}^2 + dz^2\right)$$
  Significado físico de la coordenada radial $z$: **escala de energía** (RG flow geométrico: $z \to 0$ es el ultravioleta en la frontera; $z$ grande es el infrarrojo profundo).
- **Visual Manim 3D:** Cilindro de AdS (disco de Poincaré apilado en el tiempo) con geodésicas nulas que llegan a la frontera $z=0$ en tiempo finito, y una retícula hiperbólica que se refina exponencialmente hacia el borde.

### Escena 3 — Teorías Conformes (CFT) y el Diccionario Holográfico (~75 s)
- **Idea matemática:** Simetría conforme $SO(2,d)$ igual a las isometrías de $\text{AdS}_{d+1}$. Dualidad fuerte-débil:
  $$Z_{\text{CFT}}[\phi_0] = \left. Z_{\text{grav}}[\phi] \right|_{\phi(z\to 0) = \phi_0}$$
  En el límite de Maldacena ($N \to \infty$, acoplamiento de 't Hooft $\lambda = g_{\text{YM}}^2 N \gg 1$), una CFT fuertemente acoplada es dual a gravedad clásica de Einstein en el bulk.
- **Visual Manim 2D/3D:** Tabla viva de correspondencias con flechas luminosas entre el borde (operador $\mathcal{O}$, tensor $T^{\mu\nu}$, temperatura $T$) y el bulk (campo $\phi$, métrica $g_{MN}$, horizonte negro planar).

### Escena 4 — De la Teoría de Campos a la Hidrodinámica (~60 s)
- **Idea física:** En el límite de grandes longitudes de onda ($\ell_{\text{mfp}} \ll L_{\text{var}}$), casi cualquier teoría de campos térmica se describe por conservación de energía-momento $\partial_\mu T^{\mu\nu} = 0$ en expansión de gradientes:
  $$T^{\mu\nu} = (\varepsilon + P) u^\mu u^\nu + P \eta^{\mu\nu} - \eta \sigma^{\mu\nu} - \zeta P^{\mu\nu} (\partial \cdot u) + \dots$$
- **Visual Manim 2D:** Zoom-out desde fluctuaciones cuánticas microscópicas hasta un campo de velocidades suave $\vec{u}(x,t)$ con vórtices y el tensor de cizalladura $\sigma^{\mu\nu}$ deformando un elemento de fluido.

### Escena 5 — Correspondencia Fluido-Gravedad: De Einstein a Navier-Stokes (~85 s)
- **Hilo matemático paso a paso (Bhattacharyya et al. & Bredberg et al.):**
  1. **Solución de equilibrio (orden 0):** Brana negra planar boosteada en $\text{AdS}_5$ (coordenadas de Eddington-Finkelstein entrantes) con velocidad constante $u^\mu$ y temperatura $T$ constantes: solución exacta de $R_{MN} + 4 g_{MN} = 0$.
  2. **Promoción a campos lentamente variables:** $u^\mu \to u^\mu(x)$, $T \to T(x)$. Ya no satisface Einstein exactamente: aparecen residuos de orden $\mathcal{O}(\partial)$.
  3. **Expansión perturbativa en derivadas:** $g_{MN} = g_{MN}^{(0)} + \epsilon g_{MN}^{(1)} + \epsilon^2 g_{MN}^{(2)} + \dots$
  4. **Condiciones de frontera:** Regularidad en el horizonte futuro + asintóticamente AdS (o condición de Dirichlet en hipersuperficie de corte $r = r_c$ en Bredberg et al.).
  5. **Ecuaciones de ligadura de Einstein (constraint equations):** $G_{r\mu} = 0$ se convierte exactamente en $\partial_\mu T^{\mu\nu} = 0$ — y en el límite no relativista de Bredberg et al., en las **ecuaciones incompresibles de Navier-Stokes**:
     $$\partial_t v_i + v^j \partial_j v_i - \nu \nabla^2 v_i + \partial_i P = 0, \qquad \partial_i v^i = 0$$
  6. **Resultado emblemático:** $\frac{\eta}{s} = \frac{\hbar}{4\pi k_B}$ (límite KSS).
- **Visual Manim 3D:** Tubo/lámina de horizonte negro deformándose suavemente en el bulk mientras en la frontera superior proyecta un flujo bidimensional turbulento de Navier-Stokes sincronizado en tiempo real.

### Escena 6 — Aplicaciones y Fronteras Abiertas (~55 s)
- **Aplicaciones fuera de la gravedad:** Plasma de quarks y gluones (RHIC/LHC, donde $\eta/s$ se acerca a $\frac{1}{4\pi}$), superconductores de alta $T_c$ y metales extraños (AdS/CMT), turbulencia holográfica.
- **Problemas abiertos:** Holografía en espacio plano (celestial holography) y de Sitter (dS/CFT), finitud de $N$ y correcciones cuánticas $1/N$, reconstrucción del interior del bulk.
- **Bibliografía jerarquizada (para notas/descripción):** Maldacena (1997), Gubser-Klebanov-Polyakov (1998), Witten (1998), Ammon & Erdmenger (*Gauge/Gravity Duality*), Bhattacharyya et al. (2007), Bredberg et al. (2011), Hubeny-Minwalla-Rangamani (2011).

---

## Preguntas para tu revisión de este boceto
1. ¿Prefieres enfatizar más la construcción en **$\text{AdS}_5$** (Bhattacharyya et al., fluidos conformes relativistas y $\eta/s = 1/4\pi$) o el enfoque de **hipersuperficie de corte en espacio plano** (Bredberg et al., Navier-Stokes incompresible directa)? (El boceto actual combina ambos en un arco unificado).
2. ¿Te parece bien mantener una escena dedicada exclusivamente a la geometría de AdS antes de entrar al diccionario holográfico?
