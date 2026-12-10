# Video 1 (Producción Completa 3b1b — v2 Revisada por Multiagentes): Gravedad y Mecánica Cuántica
**Duración objetivo:** ~6 min 30 s (8 clips Manim: Escenas 1, 2A-3D, 2B-2D, 3, 4, 5, 6, 7)
**Idioma:** Español (Voz: Qwen3-TTS 1.7B — Aiden, tono claro, sereno y riguroso)
**Nivel:** Pregrado avanzado en Física (geometría diferencial, MC, RG)
**Convención de signatura:** Mostly-plus $(-,+,+,+)$; etiqueta discreta `ℏ = c = 1` cuando se usan unidades naturales.
**Restricción clave:** Priorizar estructura matemática y fundamentos; evitar centrar el video en agujeros negros, radiación de Hawking o efecto Unruh. Distinguir siempre resultados establecidos de hipótesis especulativas.

---

## Sistema Visual (3b1b Dark Physics)
- **Fondo:** `#0E111A`
- **Geometría / RG:** Azul 3b1b `#58C4DD` y cian suave `#8CE0F0`
- **Mecánica Cuántica / Campos:** Dorado `#F4C430` y ámbar `#FF9F43`
- **Tensión / Divergencia:** Coral `#FC6255`
- **Resultados Establecidos / EFT:** Verde menta `#83C167`
- **Propuestas UV Especulativas:** Lavanda `#B189C6`
- **Lienzo seguro:** $x \in [-6.4, +6.4]$, $y \in [-2.75, +2.85]$ (reservando $y < -3.0$ para subtítulos y $y > 3.1$ para badges/HUD).

---

## Escena 1: El Choque de Dos Arquitecturas (2D `Scene`)
### Narración (Aiden)
1. **s1_01:** "Durante más de un siglo, la física fundamental ha descansado sobre dos pilares extraordinarios, construidos con lenguajes matemáticos profundamente distintos."
2. **s1_02:** "Por un lado, la relatividad general describe la gravedad no como una fuerza sobre un escenario fijo, sino como la curvatura dinámica del propio espacio-tiempo: el tensor métrico responde directamente al tensor de energía y momento."
3. **s1_03:** "Por otro lado, la mecánica cuántica y la teoría cuántica de campos asumen un fondo causal rígido. Sobre ese escenario fijo, los operadores evolucionan y los sistemas existen en superposición coherente de estados."
4. **s1_04:** "El conflicto aparece de inmediato: si una masa está en superposición cuántica de dos posiciones, ¿qué geometría debe tener el espacio-tiempo? Si la métrica misma entra en superposición, desaparece el reloj externo y la estructura causal fija que la teoría cuántica necesita para definirse."

### Motion Design (v2)
- Split screen 2D (`NumberPlane` no lineal izquierda en azul con $G_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}$ en `(-3.4, 2.55)` vs. retícula rígida derecha en dorado con paquete de ondas doble $|\psi_1\rangle + |\psi_2\rangle$ e $i\hbar\partial_t|\psi\rangle = \hat{H}|\psi\rangle$ en `(+3.4, 2.55)`).
- Colisión: dos masas doradas superpuestas en $x_1, x_2$ sobre dos mallas fantasma (azul y lavanda) oscilando + 3 pares de conos de luz basculando en direcciones incompatibles ($\pm 22^\circ \sin\omega t$).
- Título elegante sobre malla azul atenuada: **"Gravedad y Mecánica Cuántica"** / *"De la teoría efectiva a la estructura del espacio-tiempo"*.

---

## Escena 2A: Campos Cuánticos sobre Geometría Curva (3D `ThreeDScene`)
### Narración (Aiden)
1. **s2a_01:** "Antes de intentar cuantizar la gravedad, existe un paso intermedio completamente riguroso y bien establecido: la teoría cuántica de campos en espacios-tiempo curvos. Aquí mantenemos la métrica del espacio-tiempo como un fondo clásico fijo y cuantizamos únicamente los campos de materia, como un campo escalar cuántico."
2. **s2a_02:** "Su dinámica obedece la ecuación de Klein-Gordon covariante, construida con el operador de ondas de la geometría curva y su acoplamiento a la curvatura escalar."

### Motion Design (v2)
- Badge HUD arriba derecha: `RESULTADO ESTABLECIDO` (verde); esquina superior izquierda: `\hbar = c = 1, (-,+,+,+)`.
- Una sola `Surface` 3D curva translúcida (`resolution=(26, 26)`, `fill_opacity=0.25`, azul `#58C4DD`) con rotación ambiental suave (`rate=0.11`). Encima, retícula de puntos/vectores dorados oscilando como modos de $\hat{\phi}$ sobre la superficie.
- HUD fijo arriba (`y = 3.05`): $(\Box_g - m^2 - \xi R)\hat{\phi} = 0$.

---

## Escena 2B: El Vacío No Es Único — Bogoliubov (2D `Scene`)
### Narración (Aiden)
1. **s2b_01:** "En el espacio plano de Minkowski, la simetría de Poincaré garantiza una descomposición única en frecuencias positivas y negativas, lo que define sin ambigüedad el estado de vacío y la noción de partícula."
2. **s2b_02:** "Pero en un espacio-tiempo curvo genérico —por ejemplo, en un universo en expansión— no existe una simetría temporal global. Dos familias distintas de modos ortonormales se relacionan mediante una transformación de Bogoliubov."
3. **s2b_03:** "Si los coeficientes beta no se anulan, el vacío de un observador contiene partículas para otro. La lección es profunda: los campos cuánticos son fundamentales; las partículas, en cambio, son una noción dependiente de la geometría."

### Motion Design (v2)
- Ondas viajeras en azul ($u_k, \omega > 0$) y gris ($u_k^*, \omega < 0$) sobre un plano de modos con vector $|0\rangle$.
- Al curvarse el fondo, los ejes $(\tilde{u}_j, \tilde{u}_j^*)$ rotan proyectando una componente coral sobre $u_k^*$ (visualizando $\beta_{jk}$).
- Ecuación morphing: $\tilde{u}_j = \sum_k (\alpha_{jk} u_k + \beta_{jk} u_k^*)$ $\to$ abajo $\langle 0 | \tilde{N}_j | 0 \rangle = \sum_k |\beta_{jk}|^2 > 0$ con `Indicate` en coral sobre $\beta_{jk}$.

---

## Escena 3: Gravedad Semiclásica y sus Límites (2D `Scene`)
### Narración (Aiden)
1. **s3_01:** "El siguiente intento natural es la gravedad semiclásica: dejar la geometría completamente clásica a la izquierda, y acoplarla al valor esperado renormalizado del tensor de energía y momento cuántico a la derecha."
2. **s3_02:** "Incluso a nivel matemático, definir este valor esperado requiere procedimientos sutiles de renormalización en espacio curvo, que introducen inevitablemente contratérminos cuadráticos en la curvatura."
3. **s3_03:** "Pero el límite más revelador es físico. Imagina una masa preparada en superposición de estar a la izquierda o a la derecha, y una partícula de prueba situada frente a ella."
4. **s3_04:** "La gravedad semiclásica acopla la métrica al promedio cuántico: la fuerza apunta hacia el punto medio vacío entre ambas posiciones. Sin embargo, al medir dónde está la masa, el campo gravitacional real apunta nítidamente hacia la posición observada. La gravedad semiclásica es una excelente aproximación de campo medio, pero no puede ser la teoría fundamental."

### Motion Design (v2)
- Badge arriba derecha: `APROXIMACIÓN DE CAMPO MEDIO` (dorado).
- Arriba (`y = 2.25`): morph desde $G_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}$ hacia $G_{\mu\nu} = \frac{8\pi G}{c^4} \langle \psi | \hat{T}_{\mu\nu} | \psi \rangle_{\text{ren}}$ (azul vs. dorado).
- Debajo (`y ∈ [-2.55, 1.35]`), **dos paneles lado a lado** (triángulo isósceles: masas $L, R$ arriba y partícula de prueba $P$ desplazada perpendicularmente hacia abajo):
  - **Panel Izquierdo (Semiclásico, coral):** Líneas de campo convergen al centro vacío; vector de fuerza en $P$ apunta recto hacia el punto medio vacío; marca `X` coral.
  - **Panel Derecho (Real, verde):** $|R\rangle$ se desvanece a opacidad `0.1`, $|L\rangle$ brilla dorado sólido y las líneas + vector en $P$ giran nítidamente en diagonal hacia $|L\rangle$.

---

## Escena 4: Cuantización Perturbativa y el Gravitón (2D `Scene` — 2 Actos)
### Narración (Aiden)
1. **s4_01:** "Entonces debemos cuantizar el campo gravitacional mismo. El camino estándar de la física de partículas consiste en expandir la métrica alrededor del espacio plano de Minkowski como una pequeña perturbación métrica, escalada por la constante kappa."
2. **s4_02:** "Al linealizar la acción de Einstein-Hilbert y fijar la condición armónica, surge una ecuación de ondas para la perturbación. Al cuantizar estos modos aparece el gravitón: una partícula sin masa, de espín dos, con exactamente dos polarizaciones físicas transversales, llamadas más y cruz."
3. **s4_03:** "Sin embargo, al incluir interacciones a órdenes superiores en teoría de perturbaciones, surge una obstrucción matemática decisiva. A diferencia del electromagnetismo, donde el acoplamiento es adimensional, en gravedad la constante kappa tiene dimensión de inversa de energía; el acoplamiento efectivo crece como la energía dividida entre la masa de Planck."
4. **s4_04:** "Por análisis dimensional, cada bucle adicional en un diagrama de Feynman multiplica las divergencias ultravioletas por nuevas potencias de la energía. Para absorberlas se necesitan infinitos contratérminos de curvatura cada vez más altos: curvatura al cuadrado, curvatura al cubo, y así indefinidamente. La relatividad general es perturbativamente no renormalizable."

### Motion Design (v2)
- Badge unidades: `\hbar = c = 1`.
- **Acto 1:** Arriba $g_{\mu\nu} = \eta_{\mu\nu} + \kappa h_{\mu\nu},\; \kappa = \sqrt{32\pi G}$. Debajo, dos anillos de 20 puntos luminosos (núcleo + halo) animados con `ValueTracker` realizando las deformaciones cuadrupolares exactas $h_+$ y $h_\times$, con etiqueta `Gravitón: m = 0, espín s = 2, helicidad ±2`.
- **Acto 2:** Limpieza de anillos. Arriba pill dorado: `[\kappa] = E^{-1} = L,\; \kappa \sim M_{\text{Pl}}^{-1}`. Fila de 3 diagramas de Feynman con líneas onduladas (`ParametricFunction`) y pulsos coral: Árbol ($\sim \kappa^2 E^2$), 1 loop ($\sim \kappa^2 E^2 (\kappa\Lambda)^2$), 2 loops ($\sim \kappa^2 E^2 (\kappa\Lambda)^4$). Debajo (`y = -1.75`), fila horizontal creciente de contratérminos en coral: $c_1 R^2 + c_2 R_{\mu\nu}R^{\mu\nu} + c_3 R^3 + \dots \to \infty$.

---

## Escena 5: Gravedad como Teoría Efectiva de Campos (2D `Scene`)
### Narración (Aiden)
1. **s5_01:** "Durante décadas, la no-renormalizabilidad se interpretó como un fracaso total. Hoy sabemos que esa conclusión era precipitada. Desde la perspectiva de la teoría efectiva de campos, la relatividad general cuántica es perfectamente predictiva a energías muy por debajo de la escala de Planck."
2. **s5_02:** "Podemos escribir la acción efectiva como una expansión ordenada en potencias de la curvatura. Los términos desconocidos de alta energía quedan suprimidos por factores diminutos de la energía sobre la masa de Planck elevados a potencias crecientes."
3. **s5_03:** "Mientras tanto, los efectos cuánticos de largo alcance provienen de bucles de gravitones sin masa que generan términos no analíticos, independientes de la física desconocida del ultravioleta."
4. **s5_04:** "Gracias a ello, es posible calcular correcciones cuánticas universales y finitas al potencial gravitacional newtoniano: una corrección relativa proporcional al cuadrado de la longitud de Planck sobre la distancia al cuadrado, que añade un término cuántico que decae como el inverso del cubo de la distancia. No necesitamos la teoría final a escala de Planck para hacer gravedad cuántica rigurosa a bajas energías."

### Motion Design (v2)
- Badge verde: `RESULTADO ESTABLECIDO (E ≪ M_Pl)`.
- Barra logarítmica de energía viva (`y = 1.95`) con deslizador `ValueTracker` moviéndose desde $E \ll M_{\text{Pl}}$ (zona verde) hacia el muro $M_{\text{Pl}} \approx 1.22 \times 10^{19}\text{ GeV}$ (coral/lavanda).
- Acción efectiva (`y = 0.25`) con prefactor **corregido**:
  $$S_{\text{eff}} = \int d^4x \sqrt{-g} \left[ \frac{M_{\text{Pl}}^2}{16\pi} R + c_1 R^2 + c_2 R_{\mu\nu}R^{\mu\nu} + \mathcal{O}\!\left(\frac{R^3}{M_{\text{Pl}}^2}\right) \right]$$
  **Opacidad de $R^2, R_{\mu\nu}R^{\mu\nu}, R^3$ acoplada en tiempo real al deslizador de energía!**
- Transición al **Potencial cuántico de Donoghue** (`y = 0.25`):
  $$V(r) = -\frac{G m_1 m_2}{r} \left( 1 + 3\frac{G(m_1+m_2)}{rc^2} + \frac{41}{10\pi}\frac{G\hbar}{r^2 c^3} \right)$$
  con 3 llaves de colores (`Newton`, `Post-Newtoniano (RG)`, `Corrección cuántica 1-loop`) manteniéndose estrictamente sobre `y = -2.4`.

---

## Escena 6: El Mapa de la Gravedad Cuántica en el Ultravioleta (2D `Scene`)
### Narración (Aiden)
1. **s6_01:** "Pero cuando la energía se acerca a la escala de Planck, la expansión efectiva colapsa y debemos preguntar cuál es la verdadera estructura microscópica del espacio-tiempo. Aquí entramos en el terreno de las propuestas en investigación, que difieren en sus principios más profundos."
2. **s6_02:** "La teoría de cuerdas reemplaza partículas puntuales por objetos extendidos unidimensionales; suaviza las interacciones en el ultravioleta, exige dimensiones adicionales y supersimetría para su consistencia perturbativa, y da lugar a dualidades holográficas, aunque parte originalmente de un fondo geométrico."
3. **s6_03:** "La gravedad cuántica de bucles adopta la filosofía opuesta: independencia de fondo estricta. Reformula la relatividad general en variables de Ashtekar y cuantiza directamente el área y el volumen mediante redes de espín, produciendo una geometría discreta."
4. **s6_04:** "La seguridad asintótica propone que la gravedad sí es renormalizable, pero de forma no perturbativa, al fluir hacia un punto fijo ultravioleta bajo el grupo de renormalización."
5. **s6_05:** "Y los enfoques emergentes —holografía, termodinámica del espacio-tiempo y entrelazamiento cuántico— sugieren que la métrica misma no es fundamental, sino una descripción colectiva de grados de libertad cuánticos subyacentes."

### Motion Design (v2)
- Badge lavanda: `PROPUESTAS EN INVESTIGACIÓN (ESPECULATIVO)`.
- Cuadrícula 2×2 estricta dentro de $x \in [-6.3, 6.3],\; y \in [-2.75, 2.75]$ (`5.9u × 2.55u` por tarjeta) con **Spotlight secuencial** (tarjeta activa a `opacity=1.0`, las otras en `0.28`):
  1. **Cuerdas:** Vértice puntual con destello coral $\to$ tubo hiperbólico suave (worldsheet).
  2. **LQG:** Red de espín (grafo con aristas $j_1, j_2, j_3$) cortada por plano de área + $A = 8\pi\gamma \ell_{\text{Pl}}^2 \sum_i \sqrt{j_i(j_i+1)}$.
  3. **Seguridad Asintótica:** Flujo RG en espiral en $(g, \lambda)$ convergiendo al punto fijo dorado $(g^*, \lambda^*)$.
  4. **Gravedad Emergente:** Disco frontera con nodos dorados unidos por geodésicas hiperbólicas tejiendo el bulk azul. Al final, esta tarjeta brilla como puente a la serie.

---

## Escena 7: Problemas Abiertos, Frontera Experimental y Cierre (2D `Scene`)
### Narración (Aiden)
1. **s7_01:** "Ninguna de estas propuestas cuenta aún con confirmación experimental directa, porque la escala de Planck está quince órdenes de magnitud por encima de nuestros aceleradores. Además persisten problemas conceptuales profundos: el problema del tiempo, la construcción de observables invariantes bajo difeomorfismos y el límite clásico."
2. **s7_02:** "Sin embargo, la frontera experimental comienza a abrirse en dos frentes: los experimentos de interferometría en laboratorio para detectar si la gravedad puede entrelazar dos masas mesoscópicas en superposición, y las huellas primordiales en la polarización del fondo cósmico de microondas."
3. **s7_03:** "Comprender cómo dialogan la curvatura y el cuanto es el puente hacia una pregunta aún más audaz: ¿es el espacio-tiempo el escenario último de la realidad, o algo que emerge de leyes más profundas? En los próximos capítulos exploraremos esa idea desde la holografía, la termodinámica y el entrelazamiento cuántico."

### Motion Design (v2 — 3 Beats limpios)
- **Beat 1:** Escala rápida de 15 órdenes de magnitud ($10^4 \to 10^{19}\text{ GeV}$) arriba + 3 mini-íconos conceptuales debajo (reloj atenuándose `Problema del tiempo`, malla deslizándose `Observables invariantes`, grafo suavizándose `Límite clásico`).
- **Beat 2:** Dos ventanas lado a lado:
  - Izquierda (BMV): Dos interferómetros en rombo con arco dorado de entrelazamiento entre ramas internas + $\Delta\phi = \frac{G m^2 t}{\hbar d}$.
  - Derecha (CMB Modos B): Cuadrícula polar de segmentos spin-2 a $\pm 45^\circ$ formando un patrón real de remolino (rotacional no nulo) en azul y dorado.
- **Beat 3:** Mapa de la serie (4 nodos luminosos en `y = 0.2`): `[1] Gravedad y MC` (azul brillante) $\to$ `[2] Holografía y Fluidos` $\to$ `[3] Termodinámica` $\to$ `[4] Entrelazamiento y Geometría`. Pulso de luz viajando a lo largo de la serie y fade out elegante.
