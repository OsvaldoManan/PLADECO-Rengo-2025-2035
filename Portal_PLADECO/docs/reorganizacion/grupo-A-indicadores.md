# Grupo A · Indicadores y seguimiento

Propuesta de reorganización (solo lectura del código, sin cambios en `index.html`). Medido sobre
`Portal_PLADECO/index.html` (49.437 líneas, rama `mejora-visual`, v45.387) y `inventario-vistas.tsv`.

Vistas del grupo: `dashboard` (cap. I), `datos-vivo` y `graficos` (III), `resumen` (V), `viz`, `semaforo` y
`metas-trayectoria` (VII). **Total hoy: 5.588 palabras visibles, 35 gráficos, 2 tablas, 7 vistas en 4 capítulos.**

Convención: «palabras visibles» es el texto que se lee al abrir la vista sin abrir pestañas ni «Ver detalle».
Cada cifra citada lleva entre paréntesis la vista y, cuando ayuda, la línea o la constante JS de donde sale.

---

## 1. Qué hay hoy

### `dashboard` · Indicadores clave de Rengo (cap. I · 656 palabras · 2 gráficos · l. 9208)
- **Pregunta:** ¿cómo está la comuna hoy y qué metas tiene a 2028 y 2035? **Público:** vecinos y Concejo (es la
  primera vista de contenido; el enlace de salto y el 404 apuntan aquí).
- **Bloques:** 15 tarjetas KPI escritas a mano en HTML (cobertura preescolar 50,9%, NNA inseguros 54,4%, NNA que
  evalúa negativo 100%, 4.439 empresas, deserción 11,6%, escolaridad 11,1 años, áreas verdes 1,96 m²/hab,
  alcantarillado 77%, VIF mujer 426, robos con violencia 166, cumplimiento PLADECO anterior 40%, materialización
  30,7%, captación 6,28%, CPLT 97,89%, Web Index 0,846); gráficos `chartRengoVsNac` y `chartTransp`; callout
  «Lectura del diagnóstico»; fuente.
- **Se repite con:** `resumen` («Diagnóstico en una mirada» repite 4.439, 97,89%, +15,85 pp, 30,7%, 100% NNA,
  6,28%/13,89%); `viz` (`chartSeguridad` repite 426 y 166 con las mismas metas); `graficos` (`chartTablero` repite
  8 de los KPI; `chartBrechas` repite los anchos de las barras); `semaforo` (cobertura preescolar y áreas verdes con
  **otra línea base**, ver §4).

### `datos-vivo` · Indicadores clave interactivos (cap. III · 418 palabras · 3 gráficos · l. 14080)
- **Pregunta:** ¿cómo cambiaron prioridades ciudadanas, calidad de vida y delitos en el tiempo? **Público:** vecinos
  y técnicos.
- **Bloques:** `chartPrioridadesInt` (encuesta n=119; salud 57%, deporte 52%, cultura 52%, seguridad 48%…),
  `chartICVUInt` (ICVU 35 en 2015 → 63 en 2025), `chartDelictualInt` (CEAD 2005-2024: contra la vida 1.351, VIF
  608, drogas 81, armas 53 en 2024); bloque «Rengo en fuentes públicas» (`#fuentesPublicas`: DIPRES, MINSAL,
  CONAF, MINVU y Open-Meteo consultados en vivo, con estilos y script propios dentro de la sección).
- **Se repite con:** su intro se define como «complemento del Panel de indicadores» (`dashboard`); delitos se
  cruzan con `viz` (`chartSeguridad`) y `dashboard` (VIF, robos), con cifras que no calzan (§4).

### `graficos` · Rengo en números (cap. III · 277 palabras · 14 gráficos · l. 14326)
- **Pregunta:** ¿qué dice la evidencia cuantitativa tema por tema? **Público:** técnico.
- **Bloques:** 6 pestañas (`showAna`): Brechas y riesgos (`chartBrechas`, `chartRiesgos`, `chartVulner`),
  Benchmarking (`chartBench`, `chartRanking`), Demografía (`chartDemoProy`, `chartEtaria`, `chartPiramide`),
  Coherencia (`chartCoher`, `chartCobertura`), Género (`chartGenero`, `chartGenEje`), Seguimiento
  (`chartTablero`, `chartFreqAcc`). Casi sin texto: el contenido está en los gráficos.
- **Se repite con:** Demografía duplica `viz` (pirámide `#pyramid`) y las vistas de población del grupo B
  (`censo`, `proyeccion-poblacion`); Seguimiento duplica `semaforo` y `resumen` (`chartFreqAcc` = `plazoPills` =
  `chartPlazos` de `viz`: 112/91/22); `chartBrechas` duplica las barras de `dashboard`.

### `resumen` · Resumen ejecutivo PLADECO (cap. V · 1.370 palabras · 2 gráficos · l. 17679)
- **Pregunta:** ¿cuáles son las ideas y cifras clave del plan en una mirada? **Público:** Alcalde y Concejo (lo
  dice el propio texto).
- **Bloques:** «Síntesis interpretativa · 4 lecturas»; «Índice por parte del PLADECO» (35 enlaces con descripción y
  cifras); `#resumenGrid` (10 cifras de `RESUMEN_ITEMS`); `#plazoPills`; `#inclChips`; `chartAccEje`;
  `chartODSAcc`; «Diagnóstico en una mirada» (activos, brechas, 3 palancas, frase marco).
- **Se repite con:** `viz` (acciones por eje = donut `chartDonut`; inclusión = `chartInclusion` y `chartGrupos`;
  ODS = `#odsBars`; plazos = `chartPlazos`); `dashboard` (activos y brechas); `graficos` (`chartFreqAcc`). El
  índice repite la navegación del portal y quedará obsoleto con cualquier reorganización.

### `viz` · Panel estratégico de planificación (cap. VII · 916 palabras · 11 gráficos · l. 18004)
- **Pregunta:** ¿dónde están las brechas y cómo se reparten los esfuerzos del plan? **Público:** técnico y Concejo.
- **Bloques (15 tarjetas):** radar de 16 metas, donut 225 acciones por eje, plazos por eje, inclusión, barras ODS,
  treemap 225 acciones, 16 medidores de progreso, pirámide (63.620 hab), evolución financiera 2018-2024,
  metas LB vs 2028/2035 (10 primeras), grupos prioritarios, curva de Lorenz BIP, radar de complejidad por eje,
  waterfall patrimonial (-$1.460M → +$9.400M), seguridad pública (6 delitos con metas).
- **Se repite con:** casi todo: 3 tarjetas son las 16 metas de `semaforo` en otro formato (radar, medidores,
  `chartMetasBar`); 5 repiten la estructura del plan de `resumen`; pirámide = `graficos` y `censo`; finanzas =
  `situacion-financiera`/`cuenta-publica` (grupo F); Lorenz = `desigualdad` (grupo B/C); seguridad = `dashboard`.
  Además usa su propia copia de las metas (`METAS`, l. 23102) idéntica a `METAS_SEG` (l. 22686).

### `semaforo` · Semáforo de metas (cap. VII · 947 palabras · 3 gráficos · 2 tablas · l. 18124)
- **Pregunta:** ¿qué metas van bien y cuáles requieren atención? **Público:** Concejo (rendición trimestral).
  Es la vista más enlazada del grupo (20 referencias `#semaforo` en el código, también en el 404 y el sitemap).
- **Bloques:** aviso «Cómo leer este tablero», resumen (verde/ámbar/rojo/«Cumplimiento»), filtros, 16 tarjetas
  de meta (`METAS_SEG`), `chartBrechasMetas`, `chartProgresoEje`, `chartComparador`, tabla «Tablero de gestión
  institucional · 10 KPIs» (I-1 a I-10), callout, fuente.
- **Se repite con:** `metas-trayectoria` (mismas 16 metas, mismos valores 2024/2028/2035), `viz` (radar,
  medidores, barras), `graficos` (pestaña Seguimiento), `dashboard` (preescolar, áreas verdes, captación 6,28% =
  I-7).

### `metas-trayectoria` · Comparador temporal de metas (cap. VII · 1.004 palabras · 0 gráficos Chart.js · l. 18221)
- **Pregunta:** ¿cómo avanza cada meta año a año? **Público:** SECPLAC y Concejo.
- **Bloques:** banner «valor real anual: provisional», leyenda, filtros por eje, 16 tarjetas con sparkline SVG,
  periodicidad y responsable (todo generado por el IIFE de l. 41303). Hoy `metasSemaforo` está vacío: ninguna
  meta tiene serie real.
- **Se repite con:** `semaforo`: el propio texto dice «Extiende el Semáforo» y «no se duplican», pero cada tarjeta
  vuelve a imprimir línea base, meta 2028 y meta 2035. Casi todas sus 1.004 palabras son repetición de
  `semaforo` más la palabra «provisional».

---

## 2. Propuesta

### Idea
Hoy hay **cuatro capas que muestran lo mismo**: (a) la foto de la comuna (`dashboard`, `datos-vivo`,
`graficos`), (b) la estructura del plan (`resumen`, mitad de `viz`), (c) las 16 metas (`semaforo`,
`metas-trayectoria`, un tercio de `viz`, pestaña Seguimiento de `graficos`) y (d) gráficos que pertenecen a otros
grupos (demografía, finanzas, Lorenz). Se propone **una vista por capa** y devolver (d) a su grupo.

**7 vistas → 3 vistas** (las tres conservan su `id` actual, que es el más enlazado de cada capa):

| Vista resultante | Grupo de llegada (§5) | Reúne |
|---|---|---|
| `#dashboard` · Indicadores de Rengo | 2 · Rengo en datos | dashboard + datos-vivo + graficos (menos demografía, coherencia y seguimiento) |
| `#resumen` · El plan en una mirada | 5 · El plan | resumen + mitad «estructura del plan» de viz |
| `#semaforo` · Metas y seguimiento | 6 · Cómo se cumple | semaforo + metas-trayectoria + metas de viz + pestaña Seguimiento de graficos |

Se mueven a otros grupos (con respaldo si el otro grupo no los recibe):

| Bloque | Destino propuesto | Respaldo dentro del grupo A |
|---|---|---|
| Pestaña Demografía de `graficos` (`chartDemoProy`, `chartEtaria`, `chartPiramide`) y pirámide de `viz` (`#pyramid`) | Grupo B, vista de población (`censo` / `proyeccion-poblacion`), en «Ver detalle», junto a la tercera pirámide (`renderCensoPiramide`) | «Ver detalle» de la pestaña Por tema de `#dashboard` |
| Pestaña Coherencia de `graficos` (`chartCoher`, `chartCobertura`) | Grupo E (`coherencia` o `comparador-instrumentos`) | Por tema de `#dashboard` |
| `chartFinancial` y `chartWaterfall` de `viz` | Grupo F (`situacion-financiera`), junto a la serie de `cuenta-publica` (discrepancia ya registrada `patrimonio-municipal`) | «Ver detalle» de Hoy en `#dashboard` |
| `chartLorenz` de `viz` | Grupo B/C (`desigualdad`) | Por tema de `#dashboard` |
| `chartSeguridad` de `viz` | Grupo C (`seguridad-publica`) | Pestaña En el tiempo de `#dashboard`, junto a `chartDelictualInt` |
| «Índice por parte del PLADECO» de `resumen` | Consolidación: se regenera desde `PV.units` con el mapa final (sus descripciones traen cifras, ver §4) | «Ver detalle» al final de `#resumen` |

### Vista 1 · `#dashboard` · «Indicadores de Rengo»
**Pregunta:** ¿cómo está Rengo hoy, cómo ha cambiado y cómo se compara?
Pestañas (patrón `ana-tab`, pero con selectores acotados a la vista, ver §5):

1. **Hoy** (abierta por defecto)
   - Visible: encabezado corto (una frase), las 15 tarjetas KPI tal cual (cifra, meta 2028/2035 y barra), callout
     «Lectura del diagnóstico», fuente.
   - «Ver detalle»: `chartRengoVsNac` y `chartTransp`; nota de discrepancias de este bloque (§4: preescolar,
     transparencia nacional).
2. **En el tiempo** (contenido de `datos-vivo`, `id="datos-vivo"` en el panel)
   - Visible: los 3 gráficos interactivos con su fuente.
   - «Ver detalle»: `chartSeguridad` (respaldo) y la nota de cifras delictuales que no calzan.
3. **Por tema** (contenido de `graficos`, `id="graficos"` en el panel)
   - Subpestañas que quedan: Brechas y riesgos, Benchmarking, Género (+ respaldo de los bloques que no reciban
     otros grupos).
4. **Datos abiertos en línea** (`#fuentesPublicas`, sin cambios internos)
   - Su consulta ya se dispara con `IntersectionObserver`: al quedar en una pestaña oculta solo consulta cuando
     se abre la pestaña (mejora: hoy consulta al llegar a la vista aunque el lector no baje).

Palabras: hoy 656 + 418 + 277 = **1.351**. Visibles después: **≈ 500** (pestaña Hoy; el resto queda a un clic).
Se reescriben sin datos las dos introducciones que explican «a diferencia de…» (`datos-vivo` y `graficos`, ≈ 130
palabras) porque dejan de tener sentido en una sola vista; sus cifras ya están en los títulos de los gráficos.

### Vista 2 · `#resumen` · «El plan en una mirada»
**Pregunta:** ¿qué propone el plan y cómo se reparten sus acciones?
1. **Lecturas** (abierta): «Síntesis interpretativa · 4 lecturas» completa + `#resumenGrid` (10 cifras).
2. **El plan en cifras** (`id="viz"` en el panel): `#plazoPills`, `#inclChips`, `chartAccEje`, `chartODSAcc`
   visibles; en «Ver detalle», las tarjetas de `viz` que dicen lo mismo con otro formato: `chartDonut`,
   `chartPlazos`, `chartInclusion`, `#odsBars`, `#treemap`, `chartGrupos`, `chartRadarEje`.
3. **Diagnóstico en una mirada**: activos, brechas, palancas y frase marco (sin cambios).
4. «Ver detalle» final: índice por parte (respaldo, ver tabla anterior).

Palabras: hoy 1.370 + ≈ 450 de `viz` (encabezado y tarjetas de estructura) = **≈ 1.820**. Visibles después:
**≈ 550** (4 lecturas + grilla de 10 cifras).

### Vista 3 · `#semaforo` · «Metas y seguimiento»
**Pregunta:** ¿qué metas tiene el plan, qué tan lejos estamos y cómo se medirá el avance?
1. **Semáforo de 16 metas** (abierta): aviso «Cómo leer este tablero», resumen por color, filtros y 16 tarjetas.
   «Ver detalle»: `chartComparador`, `chartBrechasMetas`, `chartProgresoEje` y, desde `viz`, `chartRadar`,
   `#gauges` y `chartMetasBar` (los seis muestran las mismas 16 metas; se sugiere dejar visible solo uno a
   decisión de diseño).
2. **Año a año** (`id="metas-trayectoria"` en el panel): banner provisional, leyenda, filtros y tarjetas con
   sparkline. Propuesta de compactación: mientras `metasSemaforo` esté vacío, la pestaña muestra el banner y las
   sparklines sin repetir los valores 2024/2028/2035 (que siguen en la pestaña 1); cuando haya serie real,
   se muestran completas. Requiere decisión (§4).
3. **Gestión institucional · 10 KPIs**: tabla I-1 a I-10 + callout (sin cambios).
4. «Ver detalle» final: `chartTablero` y `chartFreqAcc` de `graficos` con la nota de que miden otro conjunto
   (8 indicadores del diagnóstico, no las 16 metas).

Palabras: hoy 947 + 1.004 + ≈ 300 de `viz` (radar, medidores, barras) + ≈ 40 de Seguimiento = **≈ 2.290**.
Visibles después: **≈ 450**.

### Balance del grupo

| | Hoy | Después |
|---|---|---|
| Vistas | 7 (en 4 capítulos) | 3 (en 3 grupos de llegada) |
| Palabras visibles | 5.588 | ≈ 1.500 (≈ 4.100 menos, −73%) |
| Gráficos | 35 + 16 medidores + treemap + pirámide SVG | los mismos; ≈ 9 salen a otros grupos |
| Contenido eliminado | — | ninguno con datos; solo se reescriben ≈ 130 palabras de intros «a diferencia de…» |

---

## 3. Tabla de redirecciones

El motor de vistas ya resuelve destinos interiores: `go(id)` busca `document.getElementById(id)` en cualquier
parte y muestra la vista que lo contiene (l. 40378). Basta con que **el id antiguo pase a ser el id del panel**
dentro de la vista nueva. Falta una pieza: abrir la pestaña que contiene el destino (ver §5).

| `#id` antiguo | `#id` nuevo | Pestaña o bloque |
|---|---|---|
| `#dashboard` | `#dashboard` | pestaña Hoy (sin cambio) |
| `#datos-vivo` | `#dashboard` → panel `id="datos-vivo"` | pestaña En el tiempo |
| `#fuentesPublicas` | `#dashboard` → `id="fuentesPublicas"` | pestaña Datos abiertos en línea |
| `#graficos` | `#dashboard` → panel `id="graficos"` | pestaña Por tema |
| `#resumen` | `#resumen` | pestaña Lecturas (sin cambio) |
| `#viz` | `#resumen` → panel `id="viz"` | pestaña El plan en cifras |
| `#semaforo` | `#semaforo` | pestaña Semáforo (sin cambio) |
| `#metas-trayectoria` | `#semaforo` → panel `id="metas-trayectoria"` | pestaña Año a año |
| `#mtrH`, `#fpH`, ids de `<canvas>` | sin cambio | se mueven con su bloque |

Si los grupos B, C, E o F reciben los bloques de la tabla «se mueven a otros grupos», los ids de sus `<canvas>`
viajan con ellos y no necesitan redirección (no hay enlaces `href` a ids de canvas).

Referencias que hay que revisar al mover (además de `href`): `404.html` (l. 70 `#dashboard`, l. 75 `#semaforo`),
`sitemap.xml` (`#dashboard`, `#resumen`, `#semaforo`), catálogo de secciones (l. 30536 `viz`, 30537
`datos-vivo`, 30557 `graficos`), asistente (`sec:'graficos'` l. 31122 y 31140, `sec:'semaforo'` l. 31091),
preguntas guiadas (`ancla:'metas-trayectoria'` l. 41884), `NO_ACTION_SECTIONS` (`datos-vivo`, l. 31916), iconos
de navegación (l. 7319-7326), avisos flotantes (`triggers.semaforo`, l. 32023).

---

## 4. Riesgos y dudas

### 4.1 Cifras que no coinciden entre vistas (para `window.discrepanciasDatos`)
Marcadas **[nueva]** las que no encontré registradas; las demás ya tienen entrada y solo se indica cuál.

| # | Indicador | Valor A (vista) | Valor B (vista) | Estado |
|---|---|---|---|---|
| 1 | Cobertura preescolar, línea base | 50,9% (`dashboard` KPI; `chartRengoVsNac`; `chartTablero` en `graficos`) | 47,0% (`METAS_SEG` id 1 → `semaforo`, `metas-trayectoria`; `METAS` → radar, medidores y barras de `viz`) | **[nueva]**. Metas 2028 (65%) y 2035 (75%) coinciden |
| 2 | Áreas verdes m²/hab | 1,96 y «Crítico» (`dashboard`); meta 2028 = 4 (`chartTablero`) | 3,2 y luz **verde** («En meta») en `semaforo`; meta 2028 = 6 (`METAS_SEG` id 7) | Registrada (`areas-verdes-linea-base`); añadir que el semáforo la pinta verde y la meta 2028 de `graficos` (4) |
| 3 | Empresas comunales | 4.439 (`dashboard`, `resumen`) | 4.829 (línea base de `chartTablero`, `graficos`, l. 24353) | **[nueva]** |
| 4 | Transparencia, media nacional | «+15,85 pp sobre media nacional» (`dashboard` KPI, `resumen`) → implica 82,04% | 81,76% (`chartRengoVsNac` y `chartTransp`, `dashboard`) → diferencia 16,13 pp; 70 en `chartBench` (`graficos`) | **[nueva]** |
| 5 | Ranking CPLT | «1° de O'Higgins» (`dashboard`) | «Posición 3° de 346 comunas» (`chartRanking`, `graficos`) | **[nueva]**. Ámbitos distintos, pero el comentario de l. 31093 afirma que «el portal no registra ningún ranking nacional», y `graficos` sí lo hace |
| 6 | Población de la pirámide | 63.620 hab (subtítulo de `#pyramid`, `viz`); la suma de `PYRAMID` da **62.050** (30.150 H + 31.900 M) | `chartPiramide` (`graficos`) suma **65.630** (32.230 H + 33.400 M) | **[nueva]**. Hay una tercera pirámide en `censo` (grupo B) |
| 7 | Envejecimiento 2024 | «Índice envejecimiento: 19,7%» (`#pyramid`, `viz`) | «% adulto mayor» 17,9 en 2024 (`chartDemoProy`, `graficos`) | **[nueva]** (pueden ser indicadores distintos con nombre parecido) |
| 8 | Proyección 2035 | 73.000 (`chartDemoProy`, `graficos`) | 69.631 medio / 72.523 alto (`PROY_*`, `proyeccion-poblacion`) | Registrada (`poblacion-proyeccion-2035`) |
| 9 | ODS vinculados | «16/17» (`resumenGrid`); «225 acciones vinculadas a 16 de 17 ODS» (`#odsBars`, `viz`) | `ODS_DATA` lista **13** ODS que suman 225 (`viz`) | **[nueva]** |
| 10 | Acciones del plan | «200 políticas concretas» (`resumen`, cierre de las 4 lecturas); «200 indicadores» (callout de `semaforo`) | 225 (`resumenGrid`, `viz`, `graficos`) | Registrada (`acciones-200-225`); añadir el «200 indicadores» de `semaforo`, que mezcla acciones con indicadores |
| 11 | Objetivos estratégicos | «32 Objetivos (OE)» (`resumenGrid`) | «6 ejes · 27 OE» (índice dentro del mismo `resumen`, l. 17782) | Registrada (`objetivos-32-27`): es el uso «a secas» que esa entrada advierte |
| 12 | Avance hacia la meta (barras) | `dashboard` `.kpi-bar`: deserción 43%, NNA inseguros 37%, VIF 35% | `chartBrechas` (`graficos`): deserción 57%, seguridad NNA 46%, VIF 37% | **[nueva]**. Preescolar 68, áreas verdes 22, alcantarillado 86 y escolaridad 92 sí coinciden |
| 13 | Drogas, casos 2024 | 134 «Actual 2024» (`chartSeguridad`, `viz`) | 81 en 2024 (`chartDelictualInt`, `datos-vivo`, CEAD) | **[nueva]** |
| 14 | VIF 2024 | 426 «VIF mujer» (`dashboard`, `viz`) | 608 «VIF» (`chartDelictualInt`, `datos-vivo`) | **[nueva]**, por aclarar si son series distintas (mujer vs total) |
| 15 | Tablero de seguimiento | «16 indicadores de seguimiento» (subtítulo de `chartTablero`, `graficos`) | el código dibuja **8** (`renderTablero`); y la serie se llama «Progreso a meta 2028» pero el eje dice «% hacia meta 2035» | **[nueva]** |
| 16 | Cumplimiento del plan | `dashboard`: «Cumplimiento PLADECO ant. 40%», meta 2028 60%, meta 2035 100% | `semaforo` meta 13 «Acciones PLADECO ejecutadas»: 0 → 40% → 100% | Registrada en parte (`cumplimiento-plan-anterior`); añadir que el KPI del plan anterior lleva metas 2028/2035 del plan nuevo |
| 17 | Peso del FNDR | Dependencia FNDR 54,4% (`semaforo` meta 16) | FNDR 18% (divisor del cap. VII); 80 de 225 acciones = 35,6% (`FINANC_ACC`) | **[nueva]**, cruza con el grupo F. Conceptos posiblemente distintos, sin definición visible |
| 18 | Etiqueta de eje de las metas | `semaforo`/`chartProgresoEje`: eje 3 = «Educación», eje 4 = «Urbano» | `renderGauges` (`viz`): eje 3 = «M. Ambiente», eje 4 = «Territorial»; `dashboard` pone áreas verdes en `--eje4` | Registrada (`taxonomia-ejes`, `ejes-nomenclatura`). No se renombra (regla 4) |
| 19 | Muestra NNA | «Encuesta NNA PLADECO (n=4.036)» (fuente de `viz`) | n=21 (otras vistas) | Registrada (`muestra-nna-21-4036`) |
| 20 | Patrimonio | -$1.460M (2018) → +$9.400M (2024) (`viz`) | serie 2012-2023 en `cuenta-publica` | Registrada (`patrimonio-municipal`) |

Coinciden (no requieren acción): captación 6,28% vs 13,89% (`dashboard`, `resumen` ×2, I-7 de `semaforo`);
materialización 30,7% (`dashboard`, `resumen`); robos con violencia 166 y sus metas <120/<60 (`dashboard`,
`chartSeguridad`); VIF mujer 426 con metas <300/<150 (`dashboard`, `chartSeguridad`); alcantarillado 77/83/90
(`dashboard`, `chartTablero`); escolaridad 11,1 vs 12,1 (`dashboard`, `chartRengoVsNac`); acciones por eje
58/18/14/53/32/50 y plazos 112/91/22 (`resumen`, `viz`, `graficos`); los valores de `METAS` (`viz`) y `METAS_SEG`
(`semaforo`) son idénticos hoy.

### 4.2 Contradicciones dentro de una misma vista
- **`semaforo`:** el encabezado dice «verde = vamos bien», el aviso dice que el color mide «la magnitud del
  desafío, no el avance», y el resumen muestra «En meta» y «Cumplimiento» (3 de 16 = 19% con los datos de hoy:
  3 verdes, 7 ámbar, 6 rojas). La regla de color usa una diferencia absoluta para metas crecientes
  (`m35 - lb > 40`), por lo que indicadores con números chicos salen verdes aunque estén lejos (áreas verdes 3,2 →
  9; espacios deportivos 0,9 → 2,2). Decisión del municipio: rótulos y regla.
- **`semaforo`:** al entrar, el aviso flotante dice «Rengo, 1° regional en Transparencia con 97,89%», indicador
  que no está entre las 16 metas (l. 32023).
- **`viz`:** «Click en un segmento para filtrar» en el donut: el clic llama a `document.getElementById('ejes')`,
  que no existe en el documento, y lanza error. `initFiltrosCruzados` también sale sin hacer nada por la misma
  razón, y su mapa `ejeToKPI` apunta a 16 tarjetas (índices 0-15) cuando `dashboard` tiene 15.
- **`resumen`:** «3 consensos (seguridad, salud, empleo)» frente a `chartPrioridadesInt` (`datos-vivo`), donde
  empleo es 19% (8° de 11). No es una cifra contradictoria, pero conviene que la lectura cite su fuente.
- **`graficos` · `chartBench`:** la serie «Rengo» usa los porcentajes de avance hacia la meta (parvularia 68,
  áreas verdes 22, iguales a las barras de `dashboard`) y la compara con promedios que parecen valores brutos.

### 4.3 Datos que podrían perderse al mover
- `#fuentesPublicas` lleva su `<style>` y su `<script>` dentro de la sección: hay que moverlos completos.
- Los 3 gráficos de `datos-vivo` no se dibujan desde `POR_VISTA`: los dibuja `renderGrafInteractive()`, que se
  llama al final de `renderGraficos()`, y esta sale antes si no existe `#grafPacks` (en `#documentos`, grupo F).
  Si el grupo F mueve o quita `#grafPacks`, los tres gráficos quedan en blanco sin error visible.
- La pirámide de `viz` y el `chartPiramide` de `graficos` muestran totales distintos; si se unen con la de
  `censo`, no elegir una sin registrar la discrepancia 6.
- El índice de `resumen` contiene cifras en sus descripciones (63.620 hab, 826 manzanas, 65 puntos ICT, 39/39
  archivos, etc.): al regenerarlo, conservar esas descripciones o comprobar que las cifras siguen en su vista.

### 4.4 Decisiones que necesitan al municipio
1. Línea base oficial de cobertura preescolar (50,9 o 47,0) y de áreas verdes (1,96 o 3,2).
2. Qué significa el color del semáforo y cómo se rotula el resumen («En meta», «Cumplimiento»).
3. Cuál es el tablero oficial de seguimiento: las 16 metas, los 10 KPIs institucionales o los 8 indicadores de
   `chartTablero`. Hoy conviven tres conjuntos llamados «seguimiento» o «KPI».
4. Si `metas-trayectoria` se muestra mientras no hay ninguna serie real cargada.
5. Si los gráficos de `graficos` sin fuente primaria propia (vulnerabilidad, riesgos, coherencia, género) se
   mantienen visibles o pasan a «Ver detalle» con la etiqueta «elaboración propia».

---

## 5. Esfuerzo de implementación

**Global: medio-alto.** No hay cálculos nuevos; el riesgo está en el registro de funciones por vista y en las
pestañas.

### Funciones de las que depende cada vista

| Vista | Funciones (dónde corren) | Datos |
|---|---|---|
| `dashboard` | `renderRengoVsNac`, `renderTransparencia` (`POR_VISTA['dashboard']`); `animateKPIs` (Tier 1, lee `#dashboard .kpi-value`); `initFiltrosCruzados` (lee `#dashboard .kpi`, hoy inactiva) | HTML escrito + arreglos locales en cada función |
| `datos-vivo` | `renderGrafInteractive` (vía `renderGraficos`, Tier 1); IIFE de `#fuentesPublicas` (`window.__fuentesPublicas`, `IntersectionObserver`, `beforeprint`) | arreglos locales; APIs externas |
| `graficos` | 14 funciones en `POR_VISTA['graficos']`: `renderBrechas`, `renderRiesgos`, `renderVulner`, `renderBench`, `renderRanking`, `renderDemoProy`, `renderEtaria`, `renderCoher`, `renderCobertura`, `renderGenero`, `renderGenEje`, `renderTablero`, `renderFreqAcc`, `renderPiramideDem`; `showAna` (pestañas) | arreglos locales |
| `resumen` | `renderResumen`, `renderPlazoPills`, `renderInclChips` (Tier 1); `renderAccEje`, `renderODSAcc` (`POR_VISTA`) | `RESUMEN_ITEMS`, `PLAZO_ACC`, `INCL_ACC`, `EJE_ACC_N` |
| `viz` | 15 funciones en `POR_VISTA['viz']`: `renderRadar`, `renderDonut`, `renderPlazos`, `renderInclusion`, `renderODS`, `renderTreemap`, `renderGauges`, `renderPyramid`, `renderFinancial`, `renderWaterfall`, `renderSeguridad`, `renderMetasBar`, `renderGrupos`, `renderLorenz`, `renderRadarEje`; `#vizTooltip` (l. 22310, fuera de la sección); `normMeta` | `METAS`, `EJE_ACC`, `PLAZOS`, `INCL`, `ODS_DATA`, `PYRAMID`, `FINANCIAL`, `UV_DATA` |
| `semaforo` | `renderSemaforo`, `initSemaforoFilter`, `renderComparador` (Tier 1); `renderBrechasMetas`, `renderProgresoEje` (`POR_VISTA`); `filterSemaforo` (onclick); `initToastTriggers` (observa `#semaforo`) | `METAS_SEG` |
| `metas-trayectoria` | IIFE «BLOQUE 7» (l. 41303: `render`, `renderFilters`, `estadoColor`, `serieDe`) | `METAS_SEG`, `window.metasSemaforo`, `EJES` |

### Cambios necesarios para no romper nada
1. **`POR_VISTA` (l. 39989):** las claves son ids de vista. Al fusionar, mover las listas: `dashboard` recibe las de
   `graficos` que se quedan; `resumen` recibe `renderDonut`, `renderPlazos`, `renderInclusion`, `renderODS`,
   `renderTreemap`, `renderGrupos`, `renderRadarEje`; `semaforo` recibe `renderRadar`, `renderGauges`,
   `renderMetasBar`, `renderTablero`, `renderFreqAcc`. Las que salen a otros grupos van a la clave de su nueva
   vista. Si una función queda bajo una clave que ya no es vista, **no se dibuja nunca** salvo al imprimir.
2. **Abrir la pestaña del destino:** `go()` encuentra `#datos-vivo`, `#graficos`, `#viz` o `#metas-trayectoria`
   como destino interior, pero si su panel está oculto el lector llega a la vista con la pestaña equivocada.
   Opciones: registrar `window.__pvSub['dashboard']`, `['resumen']` y `['semaforo']` con `aplicar(sub)` y
   `estado()` (mecanismo que ya existe, l. 40312), y añadir en `go()` un paso que abra el panel que contiene al
   destino. Además, `show()` reescribe la dirección como `#idDeLaVista` (l. 40346): sin `__pvSub`, el
   `#datos-vivo` del enlace se pierde de la barra de direcciones.
3. **Pestañas acotadas:** `showAna` usa `document.querySelectorAll('.ana-tab')` y `.ana-panel` globales. Si
   `#dashboard` y `#semaforo` usan pestañas con esas clases, `showAna` las mezcla. Reescribirla con raíz por vista
   y conservar el `chart.resize()` al mostrar (Chart.js mide 0 px en paneles ocultos).
4. **Una sola fuente de metas:** derivar `METAS` de `METAS_SEG` (mismo orden y valores, sin alterar cifras) para
   que radar, medidores y barras de `viz` no se desincronicen del semáforo cuando SECPLAC actualice.
5. **`MOLDE_SECCIONES`:** hoy no tiene entrada para `dashboard` (cap. I) y sí para `datos-vivo`, `graficos`,
   `resumen`, `viz`, `semaforo` y `metas-trayectoria` (l. 46880-47135). Unir preguntas y cifras en las tres
   claves que quedan; el montaje comprueba que cada cifra aparezca en la sección, así que hay que volver a
   revisar `window.sistemaGrafico.moldeAvisos` tras mover bloques.
6. **`notasSeccion`** (l. 40899 `semaforo`, l. 40980 `metas-trayectoria`): unir en `semaforo`.
7. **Referencias de navegación:** las de §3 (404, sitemap, catálogo, asistente, preguntas guiadas, iconos, avisos).
8. **`#vizTooltip`** está fuera de la sección; el treemap lo necesita donde quede.

| Vista resultante | Esfuerzo | Motivo |
|---|---|---|
| `#dashboard` | medio | 4 pestañas, mover `#fuentesPublicas` con su script, 12 funciones en `POR_VISTA`, dependencia oculta de `#grafPacks` |
| `#resumen` | bajo-medio | mover 7 tarjetas de `viz` a «Ver detalle» y sus funciones; regenerar el índice en la consolidación |
| `#semaforo` | medio | 3 pestañas, IIFE de `metas-trayectoria` (corre al cargar, sin `POR_VISTA`), unificar `METAS`, rótulos del semáforo pendientes de decisión |
