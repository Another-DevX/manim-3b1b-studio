# Boceto para Revisión — Video 4: Entrelazamiento Cuántico como Origen de la Geometría
**Estado:** Boceto completo (guion + estructura matemática + storyboard visual) listo para tu revisión antes de producir en 1080p.
**Duración estimada:** ~7 min (6 escenas)
**Estilo:** 3Blue1Brown (Manim CE 2D + 3D), Voz Aiden (Qwen3-TTS 1.7B español)
**Artículos eje:**
- Ryu & Takayanagi (2006), *Holographic Derivation of Entanglement Entropy from AdS/CFT*
- Van Raamsdonk (2010), *Building up spacetime with quantum entanglement*
- Swingle (2012), *Entanglement Renormalization and Holography*
- Jacobson (2016), *Entanglement Equilibrium and the Einstein Equation*
- Pastawski, Yoshida, Harlow & Preskill (2015), *Holographic quantum error-correcting codes (HaPPY)*

---

## Arquitectura Narrativa (6 Escenas)

### Escena 1 — Información Cuántica y Leyes de Área (~55 s)
- **Idea matemática:** Para un estado puro bipartito $|\Psi\rangle_{A\bar{A}}$, la matriz de densidad reducida $\rho_A = \operatorname{Tr}_{\bar{A}}|\Psi\rangle\langle\Psi|$ define la entropía de entrelazamiento de von Neumann:
  $$S(A) = -\operatorname{Tr}(\rho_A \ln \rho_A)$$
  En estados fundamentales con brecha (gapped) o CFTs locales, $S(A)$ obedece una **ley de área** ($S(A) \propto |\partial A|/\epsilon^{d-2}$), no de volumen: el entrelazamiento vive principalmente en la frontera.
- **Visual Manim 2D:** Red de espines en 2D dividida en región $A$ y complemento $\bar{A}$; arcos dorados de entrelazamiento cruzan principalmente el contorno $\partial A$, iluminando su perímetro.

### Escena 2 — La Fórmula de Ryu-Takayanagi y sus Generalizaciones (~70 s)
- **Resultado holográfico establecido (en AdS/CFT clásico):**
  $$S(A) = \frac{\operatorname{Area}(\gamma_A)}{4 G_N \hbar}$$
  donde $\gamma_A$ es la superficie minimal en el bulk homóloga a $A$ con $\partial \gamma_A = \partial A$.
  Mención rigurosa de sus generalizaciones: **HRT** (Hubeny-Rangamani-Takayanagi) para geometrías dependientes del tiempo (superficies extremales) y **FLM / Engelhardt-Wall** (superficie cuántica extremal con corrección $+ S_{\text{bulk}}(\Sigma_A)$).
- **Visual Manim 3D:** Disco hiperbólico de Poincaré (corte temporal de $\text{AdS}_3$): un arco $A$ en la frontera circular proyecta una geodésica minimal $\gamma_A$ (semicírculo ortogonal al borde) que se hunde en el bulk. Al agrandar $A$, $\gamma_A$ penetra más profundo en el espacio.

### Escena 3 — Experimento de Van Raamsdonk: Cortar el Entrelazamiento Rompe el Espacio (~60 s)
- **Idea física (hipótesis / intuición holográfica profunda):** Información mutua $I(A:B) = S(A)+S(B)-S(AB)$ acota correlaciones conectadas, que en el bulk decaen exponencialmente con la distancia geodésica $d(A,B)$. Al reducir continuamente el entrelazamiento entre dos mitades de la frontera, el cuello geométrico que une ambas regiones del bulk se estrecha hasta **desconectarse por completo**.
- **Visual Manim 3D:** Puente geométrico (dos regiones conectadas por un cuello suave) con haces de entrelazamiento dorados; un deslizador de entrelazamiento baja de 100% a 0%, adelgazando el puente hasta dividir el espacio-tiempo en dos universos desconectados.

### Escena 4 — Primera Ley del Entrelazamiento $\implies$ Ecuaciones Linealizadas de Einstein (~75 s)
- **Hilo matemático riguroso (Lashkari-McDermott-Van Raamsdonk, Faulkner et al., Jacobson 2016):**
  1. Perturbación del estado de vacío $\rho_A \to \rho_A + \delta \rho_A$: satisface la **primera ley del entrelazamiento**:
     $$\delta S_A = \delta \langle K_A \rangle, \qquad \rho_A = \frac{e^{-K_A}}{Z}$$
     donde $K_A$ es el **Hamiltoniano modular** (local para regiones esféricas en CFT).
  2. Aplicando Ryu-Takayanagi ($\delta S_A = \frac{\delta \operatorname{Area}(\gamma_A)}{4G_N}$) y el diccionario holográfico para $\delta \langle K_A \rangle$, la igualdad para todas las esferas $A$ en la frontera equivale exactamente a las **ecuaciones linealizadas de Einstein** en el bulk:
     $$\delta G_{\mu\nu} + \Lambda \delta g_{\mu\nu} = 8\pi G_N \, \delta T_{\mu\nu}$$
  3. Conexión con **Jacobson (2016)**: equilibrio del entrelazamiento en diamantes causales pequeños ($\delta S_{\text{total}} = 0$ a volumen fijo) recupera las ecuaciones de Einstein no lineales sin asumir AdS/CFT (hipótesis general).
- **Visual Manim 2D/3D:** Perturbación pequeña en una bola $A$ de la frontera $\to$ deformación infinitesimal de la superficie minimal $\gamma_A$ $\to$ morphing algebraico de $\delta S_A = \delta \langle K_A \rangle$ hacia $\delta G_{\mu\nu} = 8\pi G_N \delta T_{\mu\nu}$.

### Escena 5 — Redes Tensoriales, MERA y Códigos Cuánticos Holográficos (~75 s)
- **Modelos ilustrativos constructivos (toy models — claramente distinguidos de AdS/CFT completo):**
  1. **MERA (Swingle):** Red tensorial de renormalización de entrelazamiento con capas de disentanglers e isometrías. El grafo discreto tiene la misma geometría hiperbólica que un corte temporal de AdS; el corte mínimo en el grafo reproduce cualitativamente Ryu-Takayanagi.
  2. **Códigos Holográficos HaPPY (Pastawski et al.):** Teselación hiperbólica de tensores perfectos que define un **código cuántico de corrección de errores**. Un operador lógico en el bulk puede reconstruirse desde distintas subregiones de la frontera (**entanglement wedge reconstruction**), explicando cómo la localidad del bulk emerge de redundancia cuántica.
- **Visual Manim 2D:** Construcción animada capa por capa de un árbol MERA y luego una teselación hiperbólica pentagonales tipo HaPPY donde un qubit central (bulk) se protege y se reconstruye al borrar un arco de la frontera.

### Escena 6 — Síntesis de la Serie: ¿Qué está establecido y qué sigue abierto? (~50 s)
- **Mapa epistemológico claro (3 niveles):**
  - *Establecido en AdS/CFT:* Ryu-Takayanagi, HRT, primera ley $\leftrightarrow$ Einstein linealizado, reconstrucción del entanglement wedge.
  - *Modelos de juguete útiles:* MERA, códigos HaPPY (capturan estructura de entrelazamiento pero no dinámica sub-AdS completa).
  - *Hipótesis abiertas:* Emergencia del espacio-tiempo fuera de AdS (cosmología/espacio plano), origen del tiempo emergente, gravedad cuántica no perturbativa.
- **Cierre integrador:** Conectar los 4 videos de la serie en una sola visión unificada de la física teórica contemporánea.
- **Bibliografía jerarquizada:** Ryu-Takayanagi (2006), Van Raamsdonk (2010), Swingle (2012), Faulkner et al. (2013), Pastawski et al. (2015), Jacobson (2016), Rangamani & Takayanagi (*Holographic Entanglement Entropy*).

---

## Preguntas para tu revisión de este boceto
1. En la Escena 5, ¿prefieres dedicar más tiempo a **MERA** (renormalización de entrelazamiento) o a los **códigos cuánticos holográficos HaPPY** (corrección de errores y entanglement wedge)?
2. ¿Te gustaría que al producir estos 3 bocetos en el futuro mantengamos exactamente la misma identidad visual y paleta cromática del Video 1 para que funcionen como una serie coherente?
