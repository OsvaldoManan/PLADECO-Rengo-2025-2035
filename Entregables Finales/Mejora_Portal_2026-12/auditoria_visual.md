# Auditoría visual · Portal PLADECO Rengo 2025–2035

Revisión de solo lectura (no se modificó ningún archivo del repositorio). Fecha: 08-12-2026.
Objeto: `Portal_PLADECO/index.html` (47.804 líneas, 66 bloques `<style>`, 3.835 atributos `style=""`), `institucional.css` (770 líneas).
Marco: reglas no negociables de `.claude/agents/modernizacion-portal-pladeco.md`. Todo lo propuesto es presentación: no toca texto, cifras, enlaces, identificadores, logotipos ni orden.

## Método y alcance

- **Estático:** script Python sobre el CSS de los 66 bloques, `institucional.css` y los estilos en línea (recuentos de colores, tamaños, radios, sombras, `!important`, `@keyframes`, selectores redefinidos).
- **En navegador:** Chrome sin interfaz, controlado por CDP. Medí a 1440×900 y a 390×844 (emulación móvil), con tema claro emulado. El portal se sirvió con un proxy local que **inyecta** en memoria el bloque propuesto (`?css=1`) y un script de medición (`?audit=1`), sin escribir en el repositorio. También se bloqueó `sw.js` para evitar cachés.
- **Vistas medidas:** portada, `#dashboard`, `#mvv`, `#matriz` y `#mbht-bienestar`, cada una antes y después. Las corridas fueron secuenciales y con 16 s de espera.
- **Evidencias:** quedan en `/private/tmp/claude-501/s/146105489700/scratchpad/aud/`. Ahí están `B*.png`/`B*.json` (antes), `C*.png`/`C*.json` (después), `final_check.png`, el CSS probado `mejora.css` y los scripts `cmp.py`, `cdp.py` y `proxy.py`.
- **No inspeccionado o con límites:**
  - Tema oscuro: solo se revisó por código, salvo una corrida previa.
  - Gráficos Chart.js y mapas: no se dibujan sin `IntersectionObserver`.
  - Las 70 vistas restantes.
  - Impresión.
  - Lectura Fácil (`lf-mode.css`).
- **Artefactos de captura:** en las capturas «más allá del viewport» aparecen círculos negros e íconos rotos. Son artefactos de captura y no defectos del portal; comprobé que el escudo carga (`naturalWidth 173`).
- **Riesgo transversal:** existe un «corrector de legibilidad» en JS que reescribe colores en línea en tiempo de ejecución (comentario en `#sistema-visual-css`, ~l. 47.350). Cualquier cambio de color debe verificarse con ese corrector activo.

## Diagnóstico resumido (hechos medidos)

### 1. Deriva de tokens

| Medida | Valor |
|---|---|
| Colores hexadecimales distintos | **380** (4.161 usos) + **658** `rgba()` distintos |
| Tamaños de letra en px distintos | **50** (de 8 a 160 px). Los más usados: 11 px (644 declaraciones), 10,5 px (303), 12 px (298), 13 px (289), 11,5 px (283), 10 px (241) |
| Radios en px | 12 valores. Ya normalizados casi del todo a 3/5/7/10/14 + píldora |
| Sombras literales distintas | **227**, además de 7 familias de variables: `--shadow*`, `--sh-*`, `--card-shadow-*`, `--sh-glow-*`… |
| `!important` | **1.978** |
| Bloques `:root` | **31** |
| Propiedades personalizadas | **383**, de las cuales **160** tienen más de un valor distinto |

Las variables personalizadas se contradicen entre sí:

| Variable | Valores en conflicto |
|---|---|
| `--text` | 4 valores |
| `--text2` / `--text-2` | `#475569`, `#33404A` (institucional.css:473) y `#1e293b` (index.html:37274) |
| `--fs-body` | `clamp(.9rem,1.2vw,1rem)` (index.html:4110) frente a `clamp(17px,.25vw+15px,18px)` (institucional.css:570) |
| `--fs-h1` / `--fs-h2` | Dos escalas distintas: index.html:4107-4108 e institucional.css:566-567 |

Los selectores más redefinidos son:

| Selector | Redefiniciones | `!important` |
|---|---|---|
| `.hero h1` | 40 | 53 |
| `.hero` | 37 | 48 |
| `body` | 31 | — |
| `.viz-card` | 28 | — |
| `.kpi` | 24 | — |
| `.hero-title` | 22 | — |
| `.hero-stat .num` | 20 | — |
| `.group-divider-label` | 17 | 35 |
| `.sec-header h2` | 12 | — |

En total, `.sec-header` aparece en 76 reglas.

Caso `.construccion-*`: 49 reglas, con pilas de `!important` repetidas para las mismas propiedades:
- l. 3088-3137: base.
- l. 4362-4374, 4917-4924 y 5002-5005: tres capas de *overrides* móviles sobre padding, tamaño de imagen, h3 y p.
- l. 3139: `.construccion-section{display:none!important}`.

En la práctica es código muerto que mantiene vivas dos animaciones infinitas: `obraBounce` y `floatGlow`.

### 2. Tipografía

- Hay una sola familia (Poppins, 400 a 800).
- Escala efectiva a 1440 px:

| Elemento | Medida |
|---|---|
| h1 del héroe | 48/55 px |
| h2 de sección | 34,4/37 px, peso 800 |
| Bajada `.sec-header p` | **22,2 px en verde #15803d** (`--fs-sub` 18-23 px) |
| Cuerpo | 16-18 px |
| Rótulos | 10-11,5 px en mayúsculas con tracking (.08-.12 em) |

- Hay **521** declaraciones `text-transform:uppercase` y 78 valores distintos de `letter-spacing`.
- Texto bajo 12 px (medido, nodos de texto visibles):
  - Portada: 148 de 501 (30 %) a 1440 px y 159 de 496 a 390 px.
  - `#dashboard`: 119 de 314.
  - `#matriz`: 313 de 685.
- Medida de línea correcta, ya corregida en v45.362: bajada del héroe ≈58 caracteres por línea y `.sec-header p` ≈69 a 1440 px.

### 3. Contraste (WCAG, calculado)

| Par | Ratio | Dónde |
|---|---|---|
| Texto #0f172a / fondo #f8fafc | 17,06 | cuerpo |
| `.sec-header p` #15803d / #f7f8f5 | **4,71** (AA justo, en párrafos de 18-23 px) | institucional.css:214 |
| `.sec-header h2` #1F3864 / #f7f8f5 | 10,9 | institucional.css:213 |
| `--text-muted` #94a3b8 / blanco | **2,56 ✗** | 27 usos como color de texto |
| `.pv-parte-num` #758294 / blanco | **3,66 ✗** | l. 39058 (números 01-04 de «Explora el Plan») |
| Blanco / #2d9a4d (`--accent`) | **3,60 ✗** para texto normal | fondos de botón o chip con `--accent` |
| Blanco / #f5921d | **2,33 ✗** | l. 1280 (círculo numerado) |
| Blanco / #f39524 | **2,30 ✗** | `.construccion-badge-top` l. 3110 (sección oculta) |
| Ocre propuesto #A66B16 / blanco | **4,43 ✗** | no usar para texto pequeño → `#8A5A12` (5,91) |
| Verde propuesto #286453 / #F5F7F8 | 6,43 ✓ | — |
| Texto 2 propuesto #526170 / #F5F7F8 | 5,92 ✓ | — |
| Blanco / #286449 (botón principal) | 6,98 ✓ | `.hcta` sólido |
| Pie: blanco al 70 % / #0d213d | 8,44 ✓ (pero a 11 px) | `footer p` |

La **sombra de texto oscura sobre texto oscuro** no es un problema de ratio sino de nitidez: halo gris alrededor de los títulos (ver la intervención 1).

### 4. Movimiento

Inventario:
- **60** `@keyframes`; **30** se usan con `infinite`.
- La reducción de movimiento ya está bien resuelta (regla universal `prefers-reduced-motion`, ~l. 39445, y `?nofx`).
- Las apariciones al desplazarse (`.reveal`) ya fueron retiradas en v45.356.

Animaciones que corrían sin intervención del usuario (`document.getAnimations()`):
- `capituloShimmer`, en **cada** divisor de capítulo: franja degradada que se desplaza en bucle de 8 s (l. 4826).
- `mvvSpin`, un indicador de carga que sigue girando en todas las vistas. Hipótesis: el cargador del visor MVV queda renderizado aunque no esté cargando nada.
- `toastTimer`.

Bucles decorativos declarados y alcanzables:

| Animación | Elemento y línea |
|---|---|
| `fabPulse` | botón del asistente, l. 526 |
| `heroFloat` | orbes, l. 676-678 |
| `meshDrift` | l. 4204 |
| `scrollHintBounce` | l. 4209 |
| `splashOrbFloat` | l. 4195 |
| `tutBob` | l. 5548 |
| `me-wip-pulse` | l. 6306 |
| `mbhtHeroDrift` | l. 36471 |
| `mbhtPulse` | l. 36566 |
| `obraBounce`, `floatGlow` | l. 3103-3107 |
| `pulseGrp` | l. 2074 |
| `cdPulseDot` | l. 3147 |
| `pulseDot` | l. 3604 |

**Mantener:** cargas (`lsSpin`, `mvvSpin` solo mientras carga, `plGira`, `wl`, `skeletonPulse`, `shimmer`), escritura del asistente (`typingBounce`), señales tras una acción (`sectionFlash`, `kpiPulse`, `surveyHighlight`, `confettiFall`, `toast*`) y la aparición breve de la portada (`.pl-aparece`, 0,2 s).

### 5. Aspecto genérico y saturación visual (capturas)

**Portada a 1440 px:**
- Una tarjeta oscura semitransparente (`.hero-content`, l. 681) sobre una fotografía desenfocada y oscurecida (`.portal-bg` + `body::before`), que contiene a su vez la misma fotografía.
- El sello de estado va centrado dentro de una caja, en una columna alineada a la izquierda.
- Las tres llamadas a la acción se parten en **2 filas** (medido).
- El aviso «Instala el PLADECO» y dos botones flotantes tapan el pie de la foto.

**Secciones:**
- Insignia en píldora pastel con sombra `0 4px 14px rgba(0,0,0,.32)` y desenfoque (l. 657).
- Título y bajada con halo oscuro (l. 652-653).
- Bajada en verde de 22 px.
- Tarjetas con filete verde a la izquierda que saltan 4-6 px y brillan en verde al pasar el cursor; el filete pasa a naranjo (l. 39070, 2710).

**Portada «Cómo leer este PLADECO» (`#intro-rutas`):**
- Cinco colores de acento: rojo, ámbar, verde, lila y los tonos de las rutas.
- Rótulos en mayúsculas de 10,5-11 px.
- Emojis (👤 🔬 ⏱️) mezclados con íconos SVG.

**Barra superior:** cuatro bloques de color saturado para los números 01-04 (`--mc` en línea: #1e3a8a, #9a3412, #14532d, #1c304f), sin relación con los colores de las partes en «Explora el Plan» (todas verdes).

**Teléfono (390 px):** el aviso de instalación (127 px), el botón del asistente con su cierre, el botón «subir» y la barra inferior ocupan ≈ **35 %** de los 844 px de alto.

**Emojis:** 186 en el marcado visible (fuera de `<script>`): 9 en la portada (contactos del pie) y 16 en `#mvv`.

---

## Intervenciones priorizadas (14)

Todo el CSS va en **un solo** bloque `<style id="mejora-visual">` al final del `<head>`, consolidado al final de este informe.

Como hay 63 bloques `<style>` en el `<body>` posteriores al `<head>` (entre ellos `#sistema-visual-css`, el último del documento), cada regla lleva el prefijo `html body:not(#mv)`. Ese prefijo suma la especificidad de un id que siempre se cumple, y `!important` gana así a las reglas posteriores sin tocarlas.

Antes y después medido con el bloque inyectado (vistas portada, dashboard, mvv, matriz, mbht; 1440 y 390 px):

| Medida | Antes | Después |
|---|---|---|
| Textos < 12 px, portada 1440 | 148/501 | **106/501** |
| Textos < 12 px, portada 390 | 159/496 | **109/496** |
| Textos < 12 px, dashboard 1440 | 119/314 | **84/314** |
| Textos < 12 px, dashboard 390 | 125/311 | **82/311** |
| Rótulos en mayúsculas visibles, portada / dashboard 1440 | 75 / 64 | **50 / 32** |
| Rótulos en mayúsculas visibles, portada / dashboard 390 | 65 / 54 | **40 / 22** |
| Filas de llamadas a la acción del héroe a 1440 | 2 | **1** |
| Alto del aviso de instalación a 390 | 127 px | **87 px** |
| Títulos y bajadas con `text-shadow` | sí | **no** |
| Alto del documento | — | +0,3 % a +1,7 % (letra mayor); sin pérdida de contenido |

### 1. Quitar los halos oscuros de títulos, bajadas y fuentes de sección (prioridad alta · riesgo muy bajo)

- **Problema:** `text-shadow` negro al 45-50 % pensado en v45.184 para texto blanco sobre la foto de fondo. Hoy el texto es azul o gris sobre fondo claro y la sombra lo emborrona: «Indicadores Clave de Rengo» y «Misión, Visión…» se ven con aureola gris.
- **Evidencia:**
  - index.html:652 `.sec-header h2{…text-shadow:0 2px 12px rgba(0,0,0,.45),0 1px 4px rgba(0,0,0,.5)}`.
  - :653 `.sec-header p`, :658 `.sec-fuente`, :657 `.sec-header .badge{box-shadow:0 4px 14px rgba(0,0,0,.32)…;backdrop-filter:blur(4px)}`.
  - :35933 `.hero-stat .num{text-shadow…}` sobre tarjetas blancas de «Rengo en contexto».
  - Medido (computed): `text-shadow` presente en `.sec-header h2/p` y `.sec-fuente` en las 5 vistas y en ambos anchos.
- **CSS:** §1 del bloque.
- **Riesgo:** `#mbht-bienestar` lleva cabecera blanca sobre degradado propio. Sin sombra mantiene contraste (verificado visualmente en `final_check.png`).
- **Verificar:** `getComputedStyle(document.querySelector('#dashboard .sec-header h2')).textShadow === 'none'` y comparar capturas `B1440_dashboard.png` / `C1440_dashboard.png`.

### 2. Bajada de sección en gris de lectura, no en verde de 18-23 px (alta · bajo)

- **Problema:** institucional.css:214 fija `html body:not(.dark) .sec-header p{color:#15803d!important}` en párrafos de 18-23 px. El resultado es un párrafo largo de color saturado: compite con el título, rebaja el contraste a 4,71:1 y hace que los enlaces dentro sean del mismo color.
- **Agravante:** index.html:656 pone los enlaces de la bajada en `#7ddb9d!important`, color pensado para fondo oscuro.
- **CSS:** §2. Usa `--mv-texto-2` #526170 (5,97:1 medido) con enlaces en `--mv-verde`. Excluye `#mbht-bienestar`.
- **Riesgo:** bajo. Se pierde el «verde = bajada» del bloque v45.356, que es un código de color sin función informativa. Requiere visto bueno del encargado de identidad.
- **Verificar:** color computado `rgb(82, 97, 112)` en `#dashboard .sec-header p`; `#mbht-bienestar .sec-header p` sigue en `rgba(255,255,255,.92)` (medido).
- **Opcional, no probado:** bajar el tope de `--fs-sub` de 23 px a ~19-20 px (institucional.css:569), ya que una bajada de 22 px a 1440 px compite en peso con el h2 de 34 px.

### 3. Rótulos sin mayúsculas forzadas ni tracking, a 13 px (alta · bajo)

- **Problema:** 521 declaraciones `uppercase`. Afecta a los rótulos de parte y capítulo, las insignias, las etiquetas KPI y los *kickers* («LOS DESAFÍOS QUE ORIENTAN EL PLAN»). Son 10-11,5 px, con tracking de .08 a .12 em.
- **Por qué:** el texto en DOM ya está en caja mixta («Panel de indicadores comunal», «Capítulo II · 7 secciones»), así que quitar la transformación **no cambia el contenido**. Las mayúsculas a 10 px son el rasgo más «plantilla SaaS» del portal y el menos legible.
- **Evidencia:** `.pv-parte-label` l. 39060 (10 px), `.pv-card-num` l. 39071 (10,5 px), `.sec-header .badge` l. 895 / 4767 (11 px), `.kpi .kpi-label` l. 903 (11-12 px), `[class*="kicker"]` (10,5 px).
- **CSS:** §3.
- **Riesgo:** bajo. Las etiquetas KPI pasan de 1 a 2 líneas cuando llevan chip («▲ Aumentar»), y la tarjeta crece ≈17 px.
- **Verificar:** recuento de nodos visibles con `textTransform==='uppercase'` (se espera la bajada de la tabla); captura `C1440_dashboard.png`.

### 4. Insignia de sección → rótulo institucional con filete ocre (alta · bajo)

- **Problema:** las píldoras pastel (lila, rosa, crema, celeste según sección) con sombra y desenfoque son el patrón «SaaS» más repetido en las 75 secciones y no remiten a la identidad municipal.
- **Propuesta:**
  - Rótulo de texto en ocre oscuro (#8A5A12, 5,9:1) precedido de un filete horizontal de 18×2 px en ocre (#A66B16).
  - Es un guiño discreto a los surcos y linderos del valle agrícola y conversa con el acento vertical de 4 px que ya llevan los h2 (l. 3837).
  - Las variantes semánticas `.badge--info/--success/--warn/--danger` conservan su color de texto.
- **CSS:** §4. Excluye `#mbht-bienestar`, cuya insignia va sobre fondo oscuro.
- **Riesgo:** bajo. Si alguna insignia depende del fondo pastel para distinguirse, por ejemplo en las 6 variantes por eje, pierde ese código. Los colores de texto de los modificadores tienen ≥7:1 sobre fondo claro.
- **Verificar:** `#dashboard .sec-header .badge` con `background-color` transparente y CR ≥ 4,5 (medido 9,72); revisión visual de las 75 cabeceras.

### 5. Piso de 12-13 px para metadatos, fuentes y pies (alta · bajo)

- **Problema:** el 30 % de los textos visibles de la portada mide menos de 12 px.
- **Casos medidos:**

| Elemento | Antes |
|---|---|
| `.hero-stat .src` | 10,5 px |
| `footer p` | 11 px (además en blanco al 70 %) |
| `.hero-col-img figcaption` | 11,5 px |
| `.kpi .kpi-detail` | 11 px |
| `.pv-portada-head p` | 13 px |

- El bloque «lectura-tamanos» de v45.362 ya eleva `.pv-card-desc` y `.pv-parte-desc` a 14 px. No se tocan.
- **Contraste:** se suma `.pv-parte-num` #758294 (3,66:1) → #5d6b7c (5,1:1 medido).
- **CSS:** §5.
- **Riesgo:** bajo. «Unidades vecinales» pasa a 2 líneas en la tarjeta de cifra a 1440 px.
- **Verificar:** recuento de textos < 12 px (106/501 en portada); queda pendiente `#matriz` (310/685), que necesita trabajo propio.

### 6. Portada: sello de estado como nota y llamadas a la acción en una fila (media-alta · bajo)

- **Problema:**
  - El sello «PLADECO: Sin constancia de aprobación registrada / Portal: … / Actualizado…» va centrado en una caja con borde dentro de una columna alineada a la izquierda (l. 693, 6800-6802, 44771-44772). Se lee como un *widget*.
  - Las tres llamadas a la acción se parten en dos filas a 1440 px (`.hero-cta` l. 868; `.hcta` l. 871, padding 11×20).
  - La imagen lleva una sombra pesada `0 14px 40px rgba(0,0,0,.34)` (l. 839) dentro de una tarjeta que ya tiene sombra y fondo.
- **Propuesta (≥1100 px):**
  - El sello pasa a nota alineada a la izquierda con filete ocre de 3 px, sin caja. El texto es idéntico.
  - Llamadas a la acción en una fila (padding 11×15).
  - Sombra de foto mínima.
  - En móvil el héroe sigue centrado; solo se quita la sombra de texto del sello.
- **CSS:** §6.
- **Riesgo:** bajo. El sello comunica un estado sensible («Sin constancia de aprobación») y **no se toca su texto ni su visibilidad**, solo su marco. Si la sustitución de pestañas de `__tuneHero` cambia anchos, revisar entre 1100 y 1280 px.
- **Verificar:** `ctaRows` 2 → 1 (medido a 1440). Repetir a 1100, 1280 y 1920 px.
- **Pendiente de diseño, sin CSS:**
  - La «tarjeta dentro de la foto» (`.hero-content` rgba(8,22,38,.86) sobre `.portal-bg` oscurecida) repite la fotografía dos veces.
  - Alternativa a evaluar: fondo liso `--mv-azul` en el héroe y la foto solo en la columna derecha, con la cordillera como protagonista.
  - No la incluí porque `.hero` acumula 37 redefiniciones y 48 `!important`, y el cambio exige probar `__tuneHero` y el CLS medido en v45.362.

### 7. Detener los bucles decorativos; dejar el divisor de capítulo estático (media · muy bajo)

- **Problema:** la franja superior de cada divisor de capítulo se desplaza sin fin (`capituloShimmer 8s linear infinite`, l. 4826) y hay otros 13 bucles decorativos (ver el diagnóstico, punto 4).
- **Propuesta:**
  - Animación `none` en todos ellos.
  - La franja queda fija en tres tramos: azul municipal #1F3864 50 %, verde #286453 35 % y ocre #A66B16 15 %. Es una lectura sobria de «institución, territorio y cosecha».
  - Los pulsos de estado reales (hito activo del cronograma, sincronización de encuesta, estado de proceso) pasan a 3 ciclos en lugar de infinitos.
- **CSS:** §7.
- **Riesgo:** muy bajo. No afecta a cargas ni a la retroalimentación de acciones. `prefers-reduced-motion` sigue intacto.
- **Verificar:** `getComputedStyle(document.querySelector('.group-divider'),'::after').animationName === 'none'` (medido) y `document.getAnimations()` sin `capituloShimmer`.
- **Aparte, no CSS:** investigar por qué `mvvSpin` gira en todas las vistas.

### 8. Capa flotante en teléfonos: aviso de instalación compacto (media · bajo)

- **Problema:** a 390 px el aviso `.pwa-install` (l. 40137-40149, 46317) mide 127 px y, junto con el asistente, su cierre, «subir» y la barra inferior, cubre ≈35 % del alto de pantalla. Se observó en Chrome sin interfaz; falta confirmar en qué condiciones aparece en dispositivos reales.
- **CSS:** §8. Mismo texto y mismos botones, con paddings, ícono y letra ajustados.
- **Riesgo:** bajo. El botón «Instalar» queda en 40 px de alto (mínimo táctil razonable) y el cierre conserva 44×44.
- **Verificar:** alto de `.pwa-install` 127 → 87 px (medido).
- **Recomendación de comportamiento, no CSS:** mostrar el aviso solo tras una segunda visita o tras 30 s de lectura, para que no coincida con la primera pantalla.

### 9. Tarjetas-enlace: realce sobrio al pasar el cursor (media · muy bajo)

- **Problema:** `.pv-card:hover{transform:translateY(-4px);box-shadow:0 12px 28px rgba(45,154,77,.17);border-left-color:#f5921d}` (l. 39070) y `.hero-stat:hover{translateY(-6px) scale(1.03); glow verde}` (l. 2710, 3874). Es el gesto «SaaS» típico.
- **Contexto:** v45.356 (`#sistema-visual-css`) ya dejó planas las tarjetas no clicables. Aquí solo se calman las que sí son enlace: sombra suave, sin salto, el filete se mantiene verde y se añade foco visible ocre.
- **CSS:** §9.
- **Riesgo:** muy bajo.
- **Verificar:** pasar el puntero con CDP sobre `.pv-card` y comprobar `transform:none`; tabular y ver el contorno.

### 10. «El portal en 60 segundos» con un solo acento (media · bajo)

- **Problema:** la caja `#intro-rutas` (l. 7686-7747, estilos en línea) usa filetes rojo, ámbar, verde y lila, más rótulos pastel en mayúsculas de 10,5-11 px y descripciones de 11,5 px.
- **Propuesta:** un solo acento ocre claro #e3c58f (contraste ≥ 8:1 sobre #1b2c42), rótulos en caja mixta a 13 px y descripciones a 13,5 px.
- **CSS:** §10. Usa selectores de atributo `[style*=…]` porque el marcado lleva estilos en línea.
- **Riesgo:** bajo-medio. Si alguien reescribe esos `style`, los selectores dejan de coincidir; conviene pasar a clases en una edición posterior. El corrector de legibilidad en JS podría reescribir colores en línea, así que hay que verificar con él activo.
- **Verificar:** captura de `#intro-rutas` a 1440 y 390 px.

### 11. Barra superior: un solo tratamiento para 01-04 (baja-media · bajo)

- **Problema:** cuatro bloques de color saturado (`style="--mc:…"` l. 7061-7064) más la píldora PLADECO y cinco utilidades: la barra se ve recargada.
- **Por qué es seguro:** los colores no se repiten en ningún otro lugar. En «Explora el Plan» las cuatro partes van en verde, así que no codifican información.
- **Propuesta:** número con filete claro y fondo transparente. La pestaña activa conserva su subrayado verde (l. 6939).
- **CSS:** §11.
- **Riesgo:** bajo. Si el encargo decide que las partes tengan color propio, aplicarlo entonces en **todo** el recorrido (barra, «Explora el Plan» y divisores), no solo aquí.
- **Verificar:** captura de la barra a 1440 px; foco visible al tabular.

### 12. Fundación de tokens `--mv-*` y plan de consolidación (estructural · sin riesgo inmediato)

- **Problema:** 31 bloques `:root`, 383 propiedades personalizadas (160 con valores en conflicto), dos escalas tipográficas y siete familias de sombras. Cada corrección nueva se apila como otra capa con `!important`: 1.978 en total.
- **Propuesta, escala compacta que mapea los valores más usados:**

| Tipo | Valores |
|---|---|
| Color | azul #17324D (estructura) · azul municipal #1F3864 (identidad documentada en `--c-navy-base`, no modificar) · verde #286453 · ocre #A66B16 solo para filetes · ocre texto #8A5A12 · fondo #F5F7F8 · superficie #FFF · texto #243447 · texto 2 #526170 · borde #D8E0E5 |
| Letra | 13 (meta) / 14,5 (pequeño) / 17 (cuerpo) / 19 (bajada) / 21 (h3) / 26-34 (h2) / 32-50 (h1). Reemplaza los 50 tamaños actuales; 11 px y 10,5 px se absorben en 13 |
| Interlineado | 1,15 títulos · 1,3 subtítulos · 1,6 cuerpo · 1,7 narrativa (coincide con `--lh-*` existentes) |
| Pesos | 400 / 600 / 700 (800 solo en cifras grandes) |
| Radio | 4 / 8 / 12 / píldora |
| Sombra | `--mv-sombra-1` (reposo de lo clicable) y `--mv-sombra-2` (cursor, paneles) |

- **CSS:** §0. Solo declara tokens con prefijo propio, sin colisiones.
- **Plan para quien implemente, por etapas y con barrido de las 75 vistas en cada una:**
  1. Fusionar los 31 `:root` en uno.
  2. Apuntar los alias antiguos (`--text2`, `--text-2`, `--sh-*`, `--card-shadow-*`, `--fs-*`) a los `--mv-*`.
  3. Eliminar las capas `.construccion-*` (49 reglas para una sección con `display:none!important`, l. 3139).
  4. Reducir `.hero`/`.hero h1` a una sola regla.
- **Riesgo:** nulo mientras solo se declaren tokens. Alto si se reescriben los existentes de una vez.
- **Verificar:** recuentos estáticos de este informe (colores, tamaños, `!important`) en cada etapa.

### 13. Contraste del gris «muted» en tema claro (media · bajo · **no medido en navegador**)

- **Problema:** `--text-muted:#94a3b8` (2,56:1 sobre blanco) se usa 27 veces como color de texto.
- **CSS:** se redefine en `body:not(.dark)` como #64748b (4,76:1). La regla está incluida en el bloque, en §5.
- **Riesgo:** bajo. Si algún uso es un *placeholder* o un estado deshabilitado, ganará contraste, lo que es aceptable.
- **Verificar:** barrido de contraste de las 75 vistas; confirmar que el corrector JS no lo sobrescribe.
- **También en la lista de corrección**, sin CSS porque requiere revisar cada caso:
  - Blanco sobre `--accent` #2d9a4d (3,6:1) en chips o botones pequeños → usar #286453.
  - Blanco sobre #f5921d (l. 1280, 2,33:1).

### 14. Emojis en el marcado → íconos SVG del sistema (media · requiere validación editorial, sin CSS)

- **Problema:** 186 emojis en el marcado visible, mezclados con el *sprite* SVG `#ico-*` que el portal ya usa. Aparecen en el pie (✉ 📰 📷 📧 🏥 ☎ 🌱 🧒 🔬), en `#intro-rutas` (👤 🔬 ⏱️) y en las tarjetas MVV (💚 🔮 🌱 🎭). Se ven distintos en cada sistema operativo y restan seriedad institucional.
- **Por qué no hay CSS:** con CSS no se pueden retirar sin ocultar texto (regla 7).
- **Propuesta:** reemplazar cada entidad por el `<svg class="ico"><use href="#ico-…">` equivalente (los íconos ya existen: book, people, gear, search, mail…), con `aria-hidden="true"`.
- **Riesgo:** medio (es un cambio de marcado). Validar caso a caso.
- **Verificar:** recuento de emojis en `document.body.innerText`: 9 en la portada y 16 en `#mvv` antes del cambio.

---

## Pendientes y advertencias

- **`#matriz`** concentra el mayor volumen de texto pequeño: 310 de 685 nodos bajo 12 px tras el bloque. Merece un trabajo propio (chips de matriz, tablas) que no cabía en overrides de bajo riesgo.
- **Fondo de la portada:** la combinación de fotografía desenfocada y velo oscuro (`.portal-bg`, `body::before`, l. ~620-647) más la tarjeta oscura del héroe más el bloque «Explora el Plan» hace que la portada alterne oscuro, claro y oscuro (`#intro-rutas`). Recomendación de diseño: decidir un solo registro para la portada. Fuera del alcance de los overrides de bajo riesgo.
- **Encabezado de «Explora el Plan»:** en algunas corridas apareció claro y en otras oscuro (`.pv-portada-head h2` en `rgb(15,23,42)` frente a `rgb(241,245,249)`), sin relación con el bloque propuesto. No lo verifiqué a fondo; queda como hallazgo a confirmar.
- **Tema oscuro:** las reglas del bloque se acotan con `body:not(.dark)` donde cambian color. En oscuro, la bajada pasa a #c3ccd6 (≈11:1 sobre #0b1624). Falta revisión visual en oscuro.
- **Antes de integrar:**
  - Correr el verificador de sintaxis obligatorio (bloques `<script>` y llaves CSS en 0 errores).
  - Repetir el barrido de las 75 vistas en 1440 y 390 px.
  - Comparar el inventario de contenidos (el bloque no altera el DOM; las alturas del documento cambian entre +0,3 % y +1,7 % por la letra mayor).
- **Paleta:** es la propuesta del encargo, ajustada por contraste (ocre para texto #8A5A12). **No es norma oficial**; requiere validación de la Municipalidad antes de presentarla como identidad.

---

## Bloque CSS consolidado (probado por inyección, salvo la regla marcada «NO MEDIDO»)

Pegar como último elemento del `<head>`, inmediatamente antes de `</head>` (index.html, ~l. 6808):

```html
<style id="mejora-visual">
/* ═══ mejora-visual · propuesta de auditoría (no oficial) ═══════════════════════════════════════════
   Capa de ajustes de presentación. No cambia texto, cifras, enlaces, identificadores ni estructura.
   Especificidad: "body:not(#mv)" suma un id ficticio (siempre se cumple) para ganar a los bloques <style>
   que vienen DESPUÉS en el <body> (63 bloques, incluido #sistema-visual-css al final del documento).
   Paleta: punto de partida del encargo; el azul #1F3864 se conserva como color de identidad municipal
   documentado en el código (--c-navy-base). Nada aquí debe presentarse como norma gráfica oficial. */

/* §0 · Tokens propuestos (espacio de nombres --mv-* para no chocar con los 383 existentes) */
:root{
  --mv-azul:#17324D;        /* estructura, fondos oscuros          */
  --mv-azul-mun:#1F3864;    /* identidad municipal (no modificar)  */
  --mv-verde:#286453;       /* territorio, acción principal         */
  --mv-ocre:#A66B16;        /* SOLO filetes y acentos: 4,43:1 sobre blanco, no apto para texto pequeño */
  --mv-ocre-texto:#8A5A12;  /* ocre para texto: 5,91:1 sobre blanco */
  --mv-fondo:#F5F7F8;
  --mv-superficie:#FFFFFF;
  --mv-texto:#243447;       /* 11,8:1 sobre --mv-fondo */
  --mv-texto-2:#526170;     /* 5,9:1 sobre --mv-fondo  */
  --mv-borde:#D8E0E5;
  --mv-fs-meta:13px; --mv-fs-small:14.5px; --mv-fs-body:17px; --mv-fs-lead:19px;
  --mv-fs-h3:21px; --mv-fs-h2:clamp(26px,1vw + 20px,34px); --mv-fs-h1:clamp(32px,2.2vw + 18px,50px);
  --mv-r-sm:4px; --mv-r-md:8px; --mv-r-lg:12px;
  --mv-sombra-1:0 1px 2px rgba(23,50,77,.06);
  --mv-sombra-2:0 6px 18px rgba(23,50,77,.10);
}

/* §1 · Sin halos oscuros en títulos y bajadas de sección (herencia de v45.184, pensada para texto blanco
   sobre fotografía; hoy el texto es oscuro sobre fondo claro y la sombra lo emborrona) */
html body:not(#mv) .sec-header :is(h2,h3,p),
html body:not(#mv) .sec-fuente,
html body:not(#mv) .cifras-franja :is(.cf-titulo,.hero-stat .num){ text-shadow:none !important; }
html body:not(#mv) .sec-header .badge{ box-shadow:none !important; -webkit-backdrop-filter:none !important; backdrop-filter:none !important; transform:none !important; }

/* §2 · Bajada de sección en gris de lectura (no en verde de 18-23 px); enlaces legibles en claro */
/* #mbht-bienestar queda fuera: su cabecera va en blanco sobre su propio degradado oscuro (línea ~37016) */
html body:not(.dark):not(#mv) :not(#mbht-bienestar) > .sec-header p{ color:var(--mv-texto-2) !important; }
html body:not(.dark):not(#mv) :not(#mbht-bienestar) > .sec-header p a{ color:var(--mv-verde) !important; }
html body.dark:not(#mv) :not(#mbht-bienestar) > .sec-header p{ color:#c3ccd6 !important; }

/* §3 · Rótulos sin mayúsculas forzadas ni tracking, con tamaño legible */
html body:not(#mv) :is(.sec-header .badge,.pv-parte-label,.pv-card-num,.kpi .kpi-label,[class*="kicker"]){
  text-transform:none !important; letter-spacing:.01em !important; font-size:var(--mv-fs-meta) !important; font-weight:600 !important;
}

/* §4 · Insignia de sección → rótulo institucional con filete ocre (en lugar de píldora pastel) */
html body:not(#mv) :not(#mbht-bienestar) > .sec-header .badge{
  background:none !important; border:0 !important; border-radius:0 !important;
  padding:0 0 0 28px !important; position:relative; line-height:1.4 !important;
}
html body:not(#mv) :not(#mbht-bienestar) > .sec-header .badge::before{
  content:""; position:absolute; left:0; top:50%; width:18px; height:2px; background:var(--mv-ocre);
}
html body:not(.dark):not(#mv) :not(#mbht-bienestar) > .sec-header .badge:not([class*="badge--"]){ color:var(--mv-ocre-texto) !important; }

/* §5 · Tamaños mínimos en portada y tarjetas de datos (37 % de los textos de la portada estaban bajo 12 px) */
html body:not(#mv) .pv-portada-head p{ font-size:15px !important; }
html body:not(#mv) .pv-card-name{ font-size:16px !important; }
html body:not(#mv) .hero-stat .lbl{ font-size:13px !important; }
html body:not(#mv) .hero-stat .src{ font-size:12px !important; }
html body:not(#mv) .hero-col-img figcaption{ font-size:13px !important; }
html body:not(#mv) .kpi .kpi-detail{ font-size:13px !important; }
html body:not(#mv) footer p{ font-size:13px !important; line-height:1.6 !important; }
html body:not(.dark):not(#mv) .pv-parte-num{ color:#5d6b7c !important; }
/* contraste del gris «muted» en tema claro (#94a3b8 = 2,56:1 sobre blanco, 27 usos como color de texto).
   NO MEDIDO en navegador: verificar antes de integrar (ver intervención 13) */
html body:not(.dark){ --text-muted:#64748b; }

/* §6 · Portada: estado del plan como nota con filete, llamadas a la acción en una fila */
@media (min-width:1100px){
  html body:not(#mv) .hero .hero-col-txt .hero-estado{
    align-items:flex-start !important; justify-content:flex-start !important; text-align:left !important;
    background:none !important; border:0 !important; border-left:3px solid var(--mv-ocre) !important;
    border-radius:0 !important; padding:2px 0 2px 14px !important; text-shadow:none !important;
  }
  html body:not(#mv) .hero-col-txt .hero-cta{ flex-wrap:nowrap !important; justify-content:flex-start !important; max-width:none !important; gap:8px !important; }
  html body:not(#mv) .hero-col-txt .hcta{ padding:11px 15px !important; white-space:nowrap; }
}
html body:not(#mv) .hero .hero-estado{ text-shadow:none !important; }
html body:not(#mv) .hero-col-img picture{ box-shadow:0 1px 2px rgba(0,0,0,.25) !important; }

/* §7 · Movimiento: fuera los bucles decorativos; se quedan cargas, escritura del asistente y realces tras una acción */
html body:not(#mv) .group-divider::after{
  animation:none !important;
  background:linear-gradient(90deg,var(--mv-azul-mun) 0 50%,var(--mv-verde) 50% 85%,var(--mv-ocre) 85% 100%) !important;
  background-size:100% 100% !important;
}
html body:not(#mv) :is(.chatbot-fab,.hero-orb,.hero-scroll-hint,.construccion-img,.splash-orb,.tutorial-emoji,.mbht-hero,.mbht-hero-eyebrow-dot,.me-wip-banner,.cd-pulse,
  .encuesta-cta-badge .pulse-dot,.sidebar-group.active-group > .sidebar-group-title::before){ animation:none !important; }
html body:not(#mv) .hero-mesh::before, html body:not(#mv) .hero-mesh::after,
html body:not(#mv) .construccion-card::before{ animation:none !important; }
html body:not(#mv) :is(.tl-pladeco-item.tl-active .tl-p-dot,.proc-tl-status-dot.proc-tl-pulse,.survey-sync-dot){ animation-iteration-count:3 !important; }

/* §8 · Capa flotante en teléfonos: aviso de instalación compacto */
@media (max-width:768px){
  html body:not(#mv) .pwa-install{ left:8px !important; right:8px !important; padding:8px 10px !important; gap:10px !important;
    border-radius:var(--mv-r-md) !important; box-shadow:0 4px 14px rgba(0,0,0,.18) !important; }
  html body:not(#mv) .pwa-install img{ width:32px !important; height:32px !important; }
  html body:not(#mv) .pwa-install-txt strong{ font-size:14px !important; }
  html body:not(#mv) .pwa-install-txt span{ font-size:12.5px !important; }
  html body:not(#mv) .pwa-install-go{ min-height:40px !important; padding:8px 12px !important; }
}

/* §9 · Tarjetas que son enlace: realce sobrio, sin salto ni resplandor verde ni cambio a naranjo */
@media (hover:hover){
  html body:not(#mv) :is(.pv-card,.qi-ruta-card,.hero-stat):hover{ transform:none !important; box-shadow:var(--mv-sombra-2) !important; }
  html body:not(#mv) .hero-stat:hover .num{ text-shadow:none !important; }
  html body:not(#mv) .pv-card:hover{ border-left-color:var(--mv-verde) !important; }
}
html body:not(#mv) :is(.pv-card,.qi-ruta-card,.hero-stat):focus-visible{ outline:3px solid var(--mv-ocre); outline-offset:2px; }
html body:not(#mv) .pv-card{ border-radius:var(--mv-r-md) !important; }

/* §10 · «El portal en 60 segundos»: un solo acento en lugar de cinco colores */
html body:not(#mv) #intro-rutas .ir-legacy div[style*="border-left:3px solid"]{ border-left-color:rgba(227,197,143,.55) !important; }
html body:not(#mv) #intro-rutas .ir-legacy div[style*="text-transform:uppercase"]{
  color:#e3c58f !important; text-transform:none !important; letter-spacing:.01em !important; font-size:13px !important;
}
html body:not(#mv) #intro-rutas .ir-legacy div[style*="font-size:11.5px"]{ font-size:13.5px !important; }

/* §11 · Barra superior: números de parte en un solo tratamiento (filete claro), sin cuatro bloques de color */
html body:not(#mv) .topnav .tn-tab-num{
  background:transparent !important; color:#fff !important;
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.42) !important;
}
</style>
```
