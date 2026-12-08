# Grupo D · Voces y participación

Propuesta de reorganización (solo lectura y propuesta; no se tocó `index.html`). Rama `mejora-visual`, v45.387,
leída el 08-12-2026. Todas las cifras citadas salen del código, con la vista o la línea de `index.html` donde están.

Vistas del grupo (11) y su peso según `inventario-vistas.tsv`:

| Cap. | Vista | Palabras | Gráficos | Mapas | Tablas | Campos | h3 |
|---|---|---:|---:|---:|---:|---:|---:|
| II | `diagnostico-institucional` | 1.754 | 11 | 0 | 2 | 1 | 21 |
| II | `etnografia` | 1.703 | 5 | 0 | 3 | 3 | 5 |
| III | `nna` | 1.203 | 4 | 0 | 0 | 0 | 5 |
| IV | `sociedad-civil` | 1.109 | 4 | 1 | 3 | 0 | 13 |
| IV | `voz` | 1.448 | 9 | 0 | 0 | 0 | 12 |
| IV | `suenos` | 1.110 | 2 | 0 | 0 | 0 | 3 |
| IV | `voz-institucional` | 1.802 | 0 | 0 | 2 | 0 | 4 |
| IX | `galeria` | 607 | 0 | 0 | 0 | 0 | 1 |
| X | `encuesta` | 236 | 0 | 0 | 0 | 6 | 0 |
| X | `participa` | 233 | 0 | 0 | 0 | 7 | 0 |
| X | `presupuesto-participativo` | 370 | 0 | 0 | 0 | 0 | 1 |
| | **Total** | **11.575** | 35 | 1 | 10 | 17 | 65 |

Las 11 vistas están en **cinco capítulos** (II, III, IV, IX y X). Ninguna usa hoy `data-capa="detalle"` ni
`<details>`: todo el texto está a la vista.

---

## 1. Qué hay hoy

### `etnografia` · Voces desde los barrios y las instituciones (cap. II, l. 10985)
- **Pregunta:** ¿qué se escucha en los barrios y en las instituciones? Público: técnico y Concejo.
- **Bloques:** 7 tarjetas de cifras (`renderDomainStats`: 5 dominios + «40+ entrevistas» + «21 UV visitadas»);
  pestañas por dominio con 28 hallazgos (Social 10, Inst. Operativo 4, Inst. Directivo 7, Político 3,
  Convergencia 4; suma 28, verificada) y 5 citas; gráfico polar de dominios; historial CGR 2010-2024
  (24 intervenciones, suma de `CGR_DATA` verificada) y tablero CGR filtrable (`cgrTracker`); ficha de método
  cualitativo (`metodoCualitativoFicha`); radar de capacidad institucional; barras de capital social; fichas de
  índices (`indicesMetodo`); matriz de tensiones (Lewin).
- **Se repite con:** `diagnostico-institucional` (capacidad institucional y fragmentación departamental, también
  en sus brechas y en su FODA); `situacion-financiera` (hallazgos «Saneamiento financiero» −$1.460M → +$9.400M y
  «Inversión SECPLAC +900%»; tensión «Dependencia FNDR 54,4%»); `dashboard` (CPLT 97,89%); `voz` (hallazgo
  «Identidad territorial débil», con la encuesta n=119); `nna` (hallazgo «54,4% de NNA se sienten inseguros»).
  Muchos «hallazgos etnográficos» citan fuentes que no son etnográficas (INE/DEM, CPLT, balances CGR, Ranking
  SUBDERE, Carabineros + PDI).

### `diagnostico-institucional` · Funcionarios y directores municipales (cap. II, l. 9860)
- **Pregunta:** ¿cómo ven la Municipalidad quienes trabajan en ella? Público: Concejo y técnico.
- **Bloques:** introducción metodológica (Dorothy E. Smith); 6 cifras (115 entrevistados = 101 funcionarios + 14
  directores; 30 direcciones; 46 unidades; 1.855 respuestas); 6 hallazgos clave (67% capital positivo, ratio
  F:D «2.4:1», 55,9% cultura organizacional, 60 debilidades en gestión, 38% del corpus en DDEL+SECPLAN+DIDECO,
  1,1% amenazas); 4 brechas urgentes (Ley Karin, COSOC, 50% de instrumentos solo en papel, materialización
  30,7%); «la paradoja»; **7 pestañas** (`switchInstTab`): Panel general, Dimensiones, Gestión, FODA (11
  gráficos en total), Red & flujos (grafo D3 + Sankey), Actores · RSA, Citas (16 citas con buscador y filtro);
  6 implicancias estratégicas; síntesis; lectura; mirada de género; fuente.
- **Se repite con:** `voz-institucional` (mismas 115 entrevistas; sus «nudos» repiten coordinación, capacitación,
  cultura organizacional); `etnografia` (capacidad institucional, fragmentación); `sna` y `sna-gobernanza`
  (grafo de direcciones y métricas ARS); `foda` (FODA institucional enlazado desde `voz`);
  `situacion-financiera` (materialización/ejecución de inversión).

### `nna` · ¿Qué piensan los niños y jóvenes de Rengo? (cap. III, l. 14529)
- **Pregunta:** ¿cómo ven su comuna niñas, niños y adolescentes? Público: vecinos y Concejo.
- **Bloques:** 6 cifras (4.036 NNA, 27 establecimientos, 50,4% / 49,6%, 58,7% apoderados sin herramientas,
  62,1% acompañan tareas, 100% quiere participar); «la tensión central» (100% evalúa negativamente la comuna);
  grilla de 20 indicadores (`renderNNA` sobre `NNA_DIAG`); 4 gráficos: salud mental y violencia, composición
  etaria, participación y derechos, y «Voz de la ciudadanía · Ciudadanos vs NNA» (`chartSurvey`); bloque
  seguridad de doble entrada (+464% / +554%); lectura; mirada de género; fuente.
- **Se repite con:** `voz-institucional` (B3: 5 citas NNA construidas y el mismo «100%»); `voz` y
  `sociedad-civil` (comparación adultos vs NNA, con n=21); `foda` (A6 y A15: «100% NNA evalúa negativamente»);
  `resumen` y `dashboard` (la misma paradoja); `seguridad-publica` (+464% y +554% también en `foda` A1 y A3).

### `sociedad-civil` · Diagnóstico de la sociedad civil organizada (cap. IV, l. 14640)
- **Pregunta:** ¿quiénes forman el tejido asociativo y cómo se articulan? Público: vecinos organizados y técnico.
- **Bloques:** 6 cifras (95 organizaciones, 472 participantes, 89 con GPS, 74 reuniones, 30 entrevistas, 8
  grupos FODA); **6 pestañas** (`switchSCTab`): mapa Leaflet (`initSocCivMap`) con distribución por tipo y
  cronología (peak de 38 reuniones en enero 2025), FODA por actor, cruce de datos (tabla de 20 registros), red SNA
  de 13 actores y 9 temas + 9 proyectos de articulación, Actores · RSA; bloque «Análisis de frecuencia» con 4
  gráficos (top 15 temas, adultos vs NNA, distribución en dominios, entrevistas por dirección) y 4 cifras.
- **Se repite con:** `voz` (los 4 gráficos de frecuencia se calculan con los **mismos arreglos** de la encuesta
  ciudadana `PRIOR_CIU`, `INFRA_DEF`, `SALUD_DEF`, `PRIOR_NNA`; el gráfico adultos vs NNA es el mismo cálculo
  que `chartPriorComp` de `voz`); `gestion` (el gráfico «entrevistas por dirección» usa `DEPTOS`, el mismo
  arreglo que `gestion` rotula «Acciones a cargo»); `galeria` (472 firmas, 95 organizaciones);
  `diagnostico-institucional` (otra pestaña RSA, con otro conjunto de actores).

### `voz` · Voz de la ciudadanía (cap. IV, l. 15006)
- **Pregunta:** ¿qué preocupa a los vecinos y cómo evalúan su comuna? Público: vecinos y Concejo.
- **Bloques:** 6 fichas (`renderParticipStats`: 119, 21, 69%, 57%, 56%, 92%); prioridades (barras, n=119);
  evaluación de servicios 1-5; 8 gráficos (servicios, infraestructura, adultos vs NNA, emergencias, salud,
  perfil demográfico, embudo, más los 2 del FODA cualitativo); FODA cualitativo «120+ entrevistas, 14 tipos de
  actores» con 5 cifras, grilla y 6 citas (`renderFODAEntrev`); bloque inyectado «Lo que muestran las
  respuestas» (5 hallazgos verificados contra el CSV, l. 45087-45113); lectura; mirada de género; enlaces.
- **Se repite con:** `sociedad-civil` (mismos datos y mismo gráfico adultos vs NNA); `suenos` (119 + 21);
  `etnografia` (identidad débil); `foda` (A15 «66% identidad débil»); `nna` (gráfico de identidad).

### `suenos` · Sueños para Rengo 2035 (cap. IV, l. 15112)
- **Pregunta:** ¿cómo imaginan los vecinos el Rengo de 2035? Público: vecinos.
- **Bloques:** nube de etiquetas (`SUENOS`, 20 conceptos), nube de palabras interactiva en canvas
  (`WORDCLOUD_WORDS`, ~58 palabras), red de co-ocurrencias en canvas (`renderSNA`), lectura, enlaces;
  carrusel de 16 testimonios (`renderTestimonios`) con aviso «Pendientes de validación».
- **Se repite con:** `voz` (119 + 21 y las mismas prioridades: seguridad, salud, empleo); `sociedad-civil` y
  `galeria` (472 participantes, 95 organizaciones); `mvv` / imagen objetivo (enlace).

### `voz-institucional` · Voz institucional (cap. IV en `PV`, l. 15200)
- **Pregunta:** ¿qué dicen quienes ejecutarán el plan? Público: Concejo y técnico.
- **Bloques:** B1 taxonomía de 5 nudos institucionales con citas (`VOZ_NUDOS`, 15 citas construidas); B2 tabla de
  capacidades por eje (`VOZ_CAPA`, 6 filas); B3 5 citas NNA construidas (`VOZ_NNA`); B4 protocolo de
  actualización participativa (tabla); fuente y nota de transparencia.
- **Se repite con:** `diagnostico-institucional` (115 entrevistas, nudos = debilidades e implicancias); `nna`
  (4.036 y 100%). Queda **después** del divisor «Parte 03 · Qué vamos a hacer» (`#macro-planificacion`, l. ~15180)
  pero antes del divisor del capítulo V, por lo que `PV` la cuenta en el capítulo IV.

### `galeria` · Galería fotográfica (cap. IX, l. 20904)
- **Pregunta:** ¿cómo fue el proceso en imágenes y dónde están sus respaldos? Público: vecinos y Concejo.
- **Bloques:** 16 fotografías (`renderGaleria` + lightbox) con nota de procedencia inyectada (l. ~46280); 8 actas
  PDF (19 MB; 472 firmas; 95 organizaciones; sep 2024 - abr 2025).
- **Se repite con:** `sociedad-civil` y `suenos` (472 y 95); `mvv` (fotos con otra autoría, ver riesgos).

### `encuesta` · Tu opinión construye el Rengo que queremos (cap. X, l. 21100)
- **Pregunta:** ¿cómo doy mi opinión? Público: vecinos.
- **Bloques:** llamado «Encuesta activa» con enlace a Google Forms (`https://forms.gle/kZWhPKhUbS7F1XzC8`) y QR;
  mini encuesta de votación por eje (`renderMiniSurvey`, votos en Google Apps Script `BACKEND_URL`, l. 32046,
  refresco cada 30 s).
- **Se repite con:** `participa` (otro canal de opinión); `voz` (los resultados de la encuesta n=119).

### `participa` · Participa activamente (cap. X, l. 21205)
- **Pregunta:** ¿por qué medios puedo seguir el proceso y aportar? Público: vecinos.
- **Bloques:** 4 canales en pestañas: boletín (`subscribeNewsletter`), calendario (`renderCalendar`,
  `CAL_EVENTS`, 10 eventos jun-ago 2026), reporte ciudadano (`submitReport`, formulario de 5 campos), Concejo en
  vivo (YouTube).
- **Se repite con:** `presupuesto-participativo` (enlace al boletín); `encuesta`.

### `presupuesto-participativo` · Presupuesto participativo comunal (cap. X, l. 21333)
- **Pregunta:** ¿podrán los vecinos decidir parte de la inversión? Público: vecinos y Concejo.
- **Bloques:** estado «Próximamente · En evaluación», etapa actual y siguiente, fuente, 5 enlaces.
- **Se repite con:** `participa` (el calendario anuncia su lanzamiento y votación, ver riesgos).

---

## 2. Propuesta

### Idea rectora: separar «lo que se escuchó» de «cómo participar hoy»

Hoy el lector encuentra el diagnóstico participativo repartido en cuatro capítulos y las herramientas para
participar mezcladas con descargas y calculadoras. La propuesta deja **dos destinos**:

- **Lo que dijo la comunidad** (diagnóstico, pasado): quién participó, qué dijeron vecinos y organizaciones,
  qué dijeron niñas, niños y adolescentes, qué dijo la Municipalidad de sí misma.
- **Participa** (herramientas, presente): encuesta, canales y presupuesto participativo.

Además, cada vista de voces se ordena por **quién habla**, no por técnica de levantamiento, y la cifra de
participación de cada instrumento se dice **una sola vez**, en una tabla de procedencia, en vez de repetirse
con variantes en siete vistas.

### Resultado: de 11 vistas a 5

| Nueva vista | id | Reúne | Capítulo |
|---|---|---|---|
| V0 · Quiénes participaron | `#participacion` (nuevo) | galeria + tabla nueva de instrumentos (solo reorganiza cifras existentes) | Lo que dijo la comunidad |
| V1 · Vecinos, vecinas y organizaciones | `#voz` (se conserva) | voz, suenos, sociedad-civil, etnografia (28 hallazgos) | Lo que dijo la comunidad |
| V2 · Niñas, niños y adolescentes | `#nna` (se conserva) | nna + B3 de voz-institucional | Lo que dijo la comunidad |
| V3 · La Municipalidad por dentro | `#diagnostico-institucional` (se conserva) | diagnostico-institucional, voz-institucional (B1, B2, B4), bloque institucional de etnografia (CGR, capacidad, tensiones) | Lo que dijo la comunidad |
| V4 · Participa hoy | `#participa` (se conserva) | encuesta, participa, presupuesto-participativo | Participa |

Se conservan los tres `id` más enlazados (`#voz`: 8 `href` y 7 referencias JS; `#sociedad-civil`: 6 y 10 —este
pasa a pestaña—; `#diagnostico-institucional`: 5 y 3) para que el grueso de los enlaces no necesite redirección.

Alternativa para la consolidación: el §5 del prompt pone `galeria` en «El PLADECO». Aquí se propone ponerla en
V0 porque sus actas (472 firmas, 95 organizaciones) son el respaldo de las cifras de participación. Si el
consolidado prefiere «El PLADECO», V0 sigue funcionando con un enlace a las actas.

### V0 · Quiénes participaron (`#participacion`)

- **Pregunta:** ¿quién habló en el PLADECO, cuántos fueron y dónde está el respaldo?
- **Orden de bloques:**
  1. «Esta sección en breve» (molde).
  2. **Tabla de procedencia por instrumento** (visible): una fila por instrumento con universo, n, fecha, fuente
     declarada y vista donde se analiza. Filas con las cifras que hoy existen, sin elegir entre las que chocan:
     encuesta ciudadana (n=119, 8-10-2025 a 10-12-2025 según l. 45079); encuesta NNA (4.036 en 27
     establecimientos **y** n=21, ambas con aviso); entrevistas institucionales (115 = 101 + 14); sociedad civil
     (95 organizaciones, 472 participantes, 74 reuniones, 30 entrevistas, sep 2024 - abr 2025); trabajo de campo
     etnográfico («40+», «120+» o «30», según el bloque, con aviso); talleres (+300 personas y 77 JJVV, sin fecha,
     tal como lo registra `participacion-totales`). Los avisos leen `window.discrepanciasDatos`.
  3. Nota fija: «Son instrumentos distintos y no se pueden sumar» (texto ya presente en `participacion-totales`).
  4. Actas de participación: los 8 PDF en una lista compacta (nombre, tamaño, descargar). La descripción de cada
     acta va a «Ver detalle».
  5. Galería: grilla de 16 fotos con su nota de procedencia; visible la primera fila, el resto en «Ver más fotos».
- **Visible:** molde, tabla, nota, lista de actas, primera fila de fotos. **«Ver detalle»:** descripciones de
  actas, resto de la galería.

### V1 · Vecinos, vecinas y organizaciones (`#voz`)

- **Pregunta:** ¿qué preocupa a quienes viven en Rengo y qué comuna sueñan para 2035?
- **Cabecera común (visible):** molde con 3 cifras de la encuesta, tomadas del bloque ya verificado («Lo que
  muestran las respuestas», l. 45087): 75 de 119 eligen seguridad, 79 de 119 identidad débil o muy débil, 58 de
  119 quieren participar. Las fichas 56% y 92% no se borran: pasan a detalle con su aviso (ver riesgos).
- **Pestañas** (`window.__pvSub['voz']`):
  1. **Encuesta ciudadana** (por defecto; hoy `voz`). Visible: hallazgos verificados, prioridades, evaluación
     de servicios, infraestructura deficiente. «Ver detalle»: emergencias, salud, perfil demográfico, embudo,
     adultos vs NNA (se queda **una** copia de este gráfico; la de `sociedad-civil` se convierte en enlace),
     FODA cualitativo (`fodaEntrev`) con sus citas.
  2. **Sueños 2035** (hoy `suenos`). Visible: nube de palabras y lectura. «Ver detalle»: red de co-ocurrencias,
     nube de etiquetas y carrusel de testimonios con su aviso «Pendientes de validación».
  3. **Organizaciones** (hoy `sociedad-civil`). Visible: 6 cifras, mapa, distribución por tipo y cronología.
     «Ver detalle»: FODA por actor, cruce de datos, red SNA y 9 articulaciones, RSA. El bloque «Análisis de
     frecuencia» queda en detalle con rótulo corregido de procedencia (sus datos son de la encuesta n=119, no de
     las 95 organizaciones; ver riesgos) o se reemplaza por un enlace a la pestaña 1, a decisión de SECPLAC.
  4. **Trabajo de campo** (hoy `etnografia`, parte social y transversal). Visible: cifras de dominio, pestañas
     de los 28 hallazgos (se conservan los 5 dominios en una sola pieza, porque `renderEthnoTabs` los dibuja
     juntos), gráfico de dominios. «Ver detalle»: ficha de método cualitativo, capital social y su ficha.
- **Pie común:** una sola línea de fuentes por pestaña; lectura y mirada de género en «Ver detalle».

### V2 · Niñas, niños y adolescentes (`#nna`)

- **Pregunta:** ¿cómo ven su comuna y qué necesitan niñas, niños y adolescentes?
- **Orden:** molde → 6 cifras → «la tensión central» → grilla de indicadores → salud mental y violencia →
  participación y derechos → seguridad de doble entrada → «Ver detalle»: composición etaria, gráfico de
  identidad (hoy solo trae la serie de adultos aunque se titula «Ciudadanos vs NNA»), lectura, mirada de género y
  **las 5 citas construidas de `voz-institucional` B3**, con su nota de que son composiciones y no transcripciones.
- Cambio menor; la vista ya es de un solo público y un solo instrumento.

### V3 · La Municipalidad por dentro (`#diagnostico-institucional`)

- **Pregunta:** ¿cómo ven la Municipalidad quienes trabajan en ella y qué la frena para ejecutar el plan?
- **Orden:** molde → 6 cifras → 6 hallazgos clave → 4 brechas urgentes → la paradoja → pestañas:
  1. **Panel general** (hoy).
  2. **FODA y dimensiones** (fusiona las pestañas Dimensiones, Gestión y FODA: hoy son 3 de 7).
  3. **Citas** (16 citas textuales, hoy).
  4. **Nudos y capacidades** (hoy `voz-institucional` B1 y B2), con la nota de que las citas de B1 son
     construidas. Así las citas textuales (pestaña 3) y las construidas (pestaña 4) quedan rotuladas y separadas.
  5. **Control externo y capacidad** (sale de `etnografia`): historial CGR, tablero CGR, radar de capacidad,
     fichas de índices y matriz de tensiones.
  6. **Red y actores** (fusiona Red & flujos y Actores · RSA).
- **Visible:** cabecera, hallazgos, brechas, pestaña activa. **«Ver detalle»:** introducción metodológica larga,
  implicancias estratégicas, síntesis, lectura, mirada de género, protocolo B4 de `voz-institucional`.
- Coordinar con grupo F (`sna`, `sna-gobernanza`): la pestaña 6 y sus métricas ARS se parecen a esas vistas.

### V4 · Participa hoy (`#participa`)

- **Pregunta:** ¿cómo opino o sigo el plan hoy?
- **Orden:** molde → pestañas o tarjetas:
  1. **Encuesta** (hoy `encuesta`): botón, QR y mini encuesta por eje.
  2. **Canales** (hoy `participa`): boletín, reporte ciudadano, calendario, Concejo en vivo.
  3. **Presupuesto participativo** (hoy `presupuesto-participativo`): estado «en evaluación», etapas.
- Todo visible (es corto); fuentes y referencias comparadas en «Ver detalle».
- Con una sola vista, el capítulo «Participa» queda pequeño: en la consolidación puede ir como cierre de «Lo que
  dijo la comunidad» o junto a «Concejo Municipal». Requiere antes resolver las promesas que la vista no cumple
  (ver riesgos 4.3).

### Palabras visibles (estimación)

Antes = inventario medido. Después = estimación de lo que queda fuera de «Ver detalle», sumando la pestaña
activa de cada vista más las cabeceras (lo plegado sigue en el DOM y en el buscador).

| Vista nueva | Palabras hoy (origen) | Visibles después (est.) |
|---|---:|---:|
| V0 Quiénes participaron | 607 (galeria) + tabla nueva | ~400 |
| V1 Vecinos, vecinas y organizaciones | 1.448 + 1.110 + 1.109 + ~1.300 de etnografia = ~4.970 | ~1.900 |
| V2 Niñas, niños y adolescentes | 1.203 + ~150 (B3) | ~650 |
| V3 La Municipalidad por dentro | 1.754 + ~1.650 (voz-institucional sin B3) + ~400 (etnografia institucional) = ~3.800 | ~1.500 |
| V4 Participa hoy | 236 + 233 + 370 = 839 | ~550 |
| **Total** | **11.575** | **~5.000** |

Ahorro estimado: **~6.500 palabras a la vista (≈ −57%)**, sin borrar ninguna: lo que no queda visible pasa a
pestañas no activas o a «Ver detalle». Se ganan además unas 300 palabras por quitar repeticiones de
presentación (párrafos de fuente y frases «119 adultos y 21 jóvenes», «472 participantes», «115 funcionarios»
que hoy se repiten en 3 a 7 vistas), siempre dejando la cifra en la tabla de V0 y en la fuente de su vista.

---

## 3. Tabla de redirecciones

Mecanismo propuesto: el `<section>` antiguo pasa a ser un `<div>` con el **mismo id** dentro de la vista nueva
(`PV` solo crea vistas con los `<section>` hijos directos de `main`, así que el id sigue resolviendo a la vista
nueva por `viewOf`). Para abrir la pestaña correcta, registrar `window.__pvSub[nuevaVista].aplicar(sub)` y una
tabla de alias pequeña que `go()` consulte antes de `getElementById` (`#etnografia` → `go('voz','campo')`), porque
hoy `go()` sólo aplica subestados cuando la dirección trae `#vista/sub`.

| `#id` antiguo | `#id` nuevo (pestaña o bloque) |
|---|---|
| `#voz` | `#voz` (pestaña «Encuesta ciudadana», por defecto) |
| `#fodaEntrev` | `#voz/encuesta` → bloque FODA cualitativo (detalle abierto) |
| `#suenos` | `#voz/suenos` |
| `#sociedad-civil` | `#voz/organizaciones` |
| `#etnografia` | `#voz/campo` |
| `#nna` | `#nna` (sin cambio) |
| `#diagnostico-institucional` | `#diagnostico-institucional` (pestaña «Panel general») |
| `#voz-institucional` | `#diagnostico-institucional/nudos` |
| `#cgrTracker`, `#metodoCualitativoFicha`, `#indicesMetodo` | `#diagnostico-institucional/control` (los dos primeros), `#voz/campo` (ficha de método) e `#diagnostico-institucional/control` (índices) |
| `#galeria` | `#participacion/registro` |
| `#encuesta` | `#participa/encuesta` |
| `#participa` | `#participa` (pestaña «Canales») |
| `#presupuesto-participativo` | `#participa/presupuesto` |
| (nuevo) | `#participacion` |

Referencias en el código que hay que actualizar a la vez (no basta con el HTML):
`POR_VISTA` (l. 39989-40012, claves `etnografia`, `nna`, `sociedad-civil`, `suenos`, `voz`, `voz-institucional`),
`MIDEN_CONTENEDOR` (l. 40049, `renderWordCloud` y `renderSNA` atados a `'suenos'`), `MOLDE_SECCIONES`
(l. 46715 y ss., una entrada por id), `CAPAS_DETALLE` (l. 47351), metadatos por sección (l. 40926-40956), mapa de
secciones relacionadas (l. 43474-43495), enlaces de la cronología (l. 45941-45945), índice del buscador (l. 31255
y vecinas), respuesta del asistente con `ancla:'participa'` (l. 41893), íconos de navegación (l. 7325), bloques
que se inyectan buscando el id (`getElementById('voz')` l. 45113; `getElementById('galeria')` l. 46283) y el
índice del Resumen (l. 17787).

---

## 4. Riesgos y dudas

### 4.1 Cifras que no coinciden entre vistas

Marcado: **[R]** ya está en `window.discrepanciasDatos` (id entre paréntesis); **[N]** no está registrado y se
propone agregarlo.

| # | Tema | Fuente A | Fuente B | Estado |
|---|---|---|---|---|
| 1 | Tamaño encuesta NNA | `nna`, `voz-institucional`: 4.036 en 27 establecimientos | `voz`, `suenos`, `sociedad-civil`: n=21 («21 jóvenes»); comparador de instrumentos: «21 educadoras» (l. 8764) | [R] `muestra-nna-21-4036` |
| 2 | Porcentajes NNA con base 21 | `nna` (`NNA_DIAG`, `renderNNAPartic`): participa en agrupaciones 52,4%, identidad local 47,6%, usa plazas 61,9%, se siente escuchado 24% | Esos valores coinciden con 11/21, 10/21, 13/21 y ≈5/21; la vista los presenta como de 4.036 NNA. Es una hipótesis: no hay microdato en el portal | [N] |
| 3 | «100% evalúa negativamente» | `nna`, `voz-institucional`, `foda` A6/A15, `resumen`: 100% de NNA | Misma vista `nna`: identidad local 47,6%, satisfacción con el colegio 68,3%; sin definición publicada de «evalúa negativamente» | [N] |
| 4 | Composición NNA | `nna`: «50,4% mujeres / 49,6% hombres» | Comparador de instrumentos (l. 8764): «49,6% de cobertura escolar» | [N] |
| 5 | Identidad local débil (n=119) | `voz` fichas y `MOLDE_SECCIONES.voz`: 56%; `etnografia` hallazgo: «56% … débil o muy débil» | Datos `SURVEY_CIU`: débil 67 + muy débil 12 = 79 de 119 (66%); bloque verificado de `voz` (l. 45099) y `foda` A15: 66% | [N] (el error se corrigió en un bloque, l. 45083, pero sigue en las fichas, el molde y la etnografía) |
| 6 | Quiere participar | `voz` fichas, embudo y molde: 92% | `PARTICIPA.pladeco`: sí 58, tal vez 51, no 10; 92% suma sí + tal vez; bloque verificado: 58 de 119 (49%) | [N] (mismo caso) |
| 7 | Año de la encuesta ciudadana | `etnografia`: «Encuesta ciudadana 2026, n=119» | Fuente de `voz`: Encuesta Ciudadana 2025 (respuestas 8-10-2025 a 10-12-2025) | [R] `encuesta-ciudadana-anio` |
| 8 | Encuesta «de adultos» | `voz`: «119 vecinos adultos» | `SURVEY_CIU.ages`: 2 respuestas «< 18» | [N] |
| 9 | Entrevistas en profundidad | `etnografia`: 40+ | `voz`: 120+ y «30 instrumentos»; `sociedad-civil`: 30 | [R] `participacion-totales` |
| 10 | Composición de las 115 | `diagnostico-institucional`: 115 = 101 + 14 | `voz-institucional`: «115 entrevistas a funcionarios y 14 directores» (129); Resumen l. 17787: «115 funcionarios + 30 entrevistas a directores»; comparador: 116 funcionarios | [R] `entrevistas-institucionales-115` (el caso del Resumen, 115 + 30, no figura) |
| 11 | Direcciones | `diagnostico-institucional`: 30 direcciones · 46 unidades | Misma vista: «23 direcciones», «15 direcciones más activas», «8 de las 25 unidades»; `galeria`: «10 direcciones» | [R] `direcciones-municipales` (falta «25 unidades» frente a 46) |
| 12 | Base del Sankey | `diagnostico-institucional`: «flujo de las 1.216 respuestas» | Datos del Sankey (l. 29656-29671): suman 904 (= menciones FODA); DDEL 160 en el Sankey frente a «DDEL (260 resp.)» en hallazgos | [N] |
| 13 | Ratio F:D | `diagnostico-institucional` y molde: «2.4:1» (punto decimal) | Regla 6 del prompt: coma decimal (2,4:1). 610/249 = 2,45 | [N] (forma, no dato) |
| 14 | COSOC | `diagnostico-institucional` brecha 2: «organismo informativo» | Misma vista, lectura: «COSOC sin sesionar»; `voz-institucional`: citas «validadas por COSOC» | [N] |
| 15 | «Entrevistas por dirección» | `sociedad-civil`: «225 entrevistas … por dirección municipal» (`DEPTOS`) | `gestion` usa el mismo `DEPTOS` como «Acciones a cargo» (225 acciones); 115 entrevistas institucionales | [N] |
| 16 | «285 menciones en 8 dominios» | `sociedad-civil`, subtítulo | `renderDistribTematica` suma 794 (233 + 75 + 277 + 89 + 48 + 36 + 27 + 9) | [N] |
| 17 | Procedencia del análisis de frecuencia | `sociedad-civil`: «menciones de las 95 organizaciones (472 participantes)» | Los 4 gráficos leen `PRIOR_CIU`, `INFRA_DEF`, `SALUD_DEF`, `PRIOR_NNA`: encuesta n=119 y n=21 | [N] |
| 18 | Organizaciones | `sociedad-civil`: 95 convocadas, 89 con GPS | `etnografia` y molde: «330 organizaciones vigentes» (Catastro DIDECO 2025) | [R] `sociedad-civil-ubicacion` cubre 89/95; 330 [N] |
| 19 | «Más de 500 voces» | `suenos` testimonios | Fuente de la misma vista: 472 en actas | [R] `testimonios-procedencia` |
| 20 | 140 personas y entrevistas | `suenos`: «140 personas encuestadas (119 + 21)» | Misma vista: nube «en encuestas y entrevistas (n=140)» y fuente con talleres y entrevistas | [N] |
| 21 | Conceptos de la nube | Molde de `suenos`: «55+ conceptos» | `SUENOS` tiene 20 y `WORDCLOUD_WORDS` ~58, con pesos distintos para la misma idea («Más segura» 42 frente a «Seguridad» 92) | [N] |
| 22 | Consensos adultos-NNA | Lectura de `voz`: «seguridad, salud y empleo encabezan … en todos los segmentos» | `PRIOR_NNA`: empleo 4 de 21 (empatado en el 6.º lugar) | [N] |
| 23 | Gráfico «Ciudadanos vs NNA» | `nna`, título del gráfico | `renderSurveyChart` dibuja solo la serie de ciudadanos (n=119) | [N] |
| 24 | Inseguridad NNA | `etnografia` y molde: «54,4% de NNA se sienten inseguros» (Diagnóstico Infancia 2025, n=4.036) | El dato no aparece en `nna`; 54,4% es también la cifra de dependencia FNDR en la misma vista | [N] |
| 25 | Validación de citas NNA | `voz-institucional` B4: valida el «Programa Más Adultos Mayores Autovalentes» | Programa de adultos mayores validando citas de NNA; parece un error de asignación | [N] |
| 26 | Eje de las citas | `voz-institucional`: etiquetas de eje en citas NNA | Numeración oficial | [R] `voz-nna-ejes` (las de `VOZ_CAPA`, «E2 · Inclusión Digital», etc., no figuran; no renombrar, regla 4) |
| 27 | Inversión | `diagnostico-institucional`: materialización 30,7% (desde 49,4%) | `situacion-financiera` (molde): ejecución 32,2% (era 76% en 2018) | [N] posible métrica distinta; consultar a grupo F |
| 28 | Cumplimiento del plan anterior | `etnografia`: 40% | `argumentario`: ~52% | [R] `cumplimiento-plan-anterior` |
| 29 | Autoría de fotos | `galeria`: Equipo de comunicaciones | `mvv`: Elaboración SECPLAC | [R] `autoria-fotos-institucionales` |
| 30 | Prioridad seguridad | Asistente (l. 31041): «70% de los ciudadanos» | 75 de 119 = 63% | [N] (fuera del grupo, mismo dato) |

### 4.2 Datos que podrían perderse al mover HTML

- **Lienzos que miden su contenedor:** `renderWordCloud` y `renderSNA` (`suenos`) y los gráficos de
  `diagnostico-institucional` que se dibujan al hacer scroll. Dentro de una pestaña oculta medirían 0 px y
  quedarían en blanco (ya pasa con 3 lienzos de `diagnostico-institucional`, l. 40047). Hay que dibujarlos al
  activar la pestaña y actualizar `MIDEN_CONTENEDOR`.
- **Mapa Leaflet `mapSC`:** dentro de una pestaña oculta necesita `invalidateSize()` al mostrarse.
- **Pestañas dentro de pestañas:** `sociedad-civil` (6) y `diagnostico-institucional` (7) ya tienen pestañas.
  Si se anidan, conviene aplanarlas como se propone (V3 baja de 7 a 6 pestañas, con la de `voz-institucional`
  y la de control incluidas; V1 deja las sub-pestañas de organizaciones en «Ver detalle»).
- **Bloques inyectados:** «Lo que muestran las respuestas» se monta en `#voz` y la nota de procedencia en
  `#galeria`; si cambia el contenedor, dejan de montarse en silencio (`return 0`).
- **`renderIndicesFichas`** dibuja las dos fichas (capacidad y capital social) en un solo contenedor; separar
  capital social (V1) de capacidad (V3) exige partir la función o dejar ambas en V3.
- **Citas:** las 16 citas textuales de `diagnostico-institucional` y las 15 construidas de `voz-institucional`
  quedan en la misma vista; deben ir en pestañas distintas y rotuladas, o se confunden.

### 4.3 Promesas de la sección «Participa» que el código no cumple (decisión municipal)

- **Reporte ciudadano:** `submitReport` (l. 32965) guarda solo en `localStorage` del navegador, pero responde
  «Te contactaremos … en máximo 5 días hábiles» y la fuente dice «canalizados vía OIRS municipal». El reporte no
  sale del equipo de quien lo escribe.
- **Boletín:** `subscribeNewsletter` (l. 35405) guarda en `localStorage` («sin backend», dice el comentario) y
  responde «¡Suscripción registrada! Recibirás las novedades».
- **Calendario:** `CAL_EVENTS` trae eventos de junio a agosto de 2026, hoy pasados, entre ellos «Sesión Concejo
  Municipal · Aprobación PLADECO» (1-jun-2026), «Lanzamiento Presupuesto Participativo 2026» (5-jul) y «Votación
  Presupuesto Participativo (vinculante)» (3-ago), mientras `presupuesto-participativo` dice «Próximamente · En
  evaluación» y `cronologia-aprobacion-concejo` [R] registra que la aprobación no está acreditada.
- **Encuesta:** el llamado dice «Encuesta activa» y enlaza un Google Forms; la encuesta analizada en `voz` cerró
  el 10-12-2025. No consta si el formulario sigue recibiendo respuestas ni quién las procesa.

Estas cuatro piezas definen si V4 puede llamarse «Participa hoy». Se propone registrarlas en
`discrepanciasDatos` y que el municipio decida: conectar a un canal real (OIRS, correo), declarar en pantalla que
son demostrativas, o retirarlas del recorrido principal.

### 4.4 Afirmaciones sin dato visible

- «Mirada de género» de `nna`: «las adolescentes mujeres reportan mayor ansiedad y menor acceso a salud mental»;
  `NNA_DIAG` no trae datos por sexo.
- «Mirada de género» de `voz`: preferencias distintas de mujeres y hombres; `SURVEY_CIU` no trae prioridades por
  sexo (sí el 69% de mujeres, 82 de 119, que coincide).
- Embudo de `voz`: «Conocen PLADECO 100%» y «Desean talleres 49%» no tienen arreglo de datos de respaldo.

### 4.5 Decisiones que necesitan al municipio

1. Tamaño oficial de la encuesta NNA (4.036 o 21) y si los porcentajes de participación se calcularon con 21.
2. Número de entrevistas en profundidad (40+, 120+ o 30) y de entrevistas institucionales (115, 129 o 145).
3. Si el análisis de frecuencia de `sociedad-civil` se rotula como encuesta ciudadana o se retira de esa vista.
4. Qué hacer con reporte, boletín, calendario y encuesta (4.3).
5. Si `galeria` va a «Quiénes participaron» (esta propuesta) o a «El PLADECO» (§5).

---

## 5. Esfuerzo de implementación y funciones JS

| Vista nueva | Esfuerzo | Motivo |
|---|---|---|
| V0 `#participacion` | Medio | Vista nueva, tabla que lee `discrepanciasDatos`, mover galería y su inyección de procedencia |
| V1 `#voz` | Alto | Cuatro orígenes, lienzos que miden contenedor, mapa Leaflet, sub-pestañas de sociedad civil, `POR_VISTA` por pestaña |
| V2 `#nna` | Bajo | Agrega B3 de `voz-institucional` y plegados |
| V3 `#diagnostico-institucional` | Alto | Reordenar 7 pestañas, sumar `voz-institucional` y el bloque institucional de `etnografia`, gráficos dibujados al hacer scroll |
| V4 `#participa` | Bajo en HTML, medio por las decisiones de 4.3 | Mover tres bloques cortos |

Funciones de las que depende cada vista de hoy (mover el HTML sin cambiar los id evita romperlas; si cambian
los id, hay que tocar cada función):

| Vista de hoy | Funciones y contenedores |
|---|---|
| `etnografia` | `renderDomainStats` (`domainStats`), `renderEthnoTabs` + `showEthno` (`ethnoTabs`, `ethnoPanels`; corre en el arranque, l. 28949), `renderDomainChart` (`chartDomains`), `renderCGRChart` (`chartCGR`), `renderCGRTracker` (`cgrTracker`, `window.fiscalizacionesCGR`), `renderMetodoCualitativo` (`metodoCualitativoFicha`, `window.metodoCualitativo`), `renderCapacity` (`chartCapacity`), `renderSocCap` (`chartSocCap`), `renderIndicesFichas` (`indicesMetodo`, `window.indicesInstitucionales`), `renderTensions` (`chartTensions`). Datos: `ETHNO_DOMAINS`, `ETHNO_QUOTES`, `CGR_DATA`. Ficha de fuentes de gráficos en l. 42432-42436 |
| `diagnostico-institucional` | `switchInstTab` (7 paneles `inst-panel-*`), `renderInstPanel` y siguientes (`renderInstDimensiones`, `renderInstGestion`, `renderInstFoda`; 11 lienzos `chartInst*`, dibujados por `IntersectionObserver`), `renderInstSNA` + `filterSNAInst` + `updateSNAInstStats` (D3, `snaInstGraph`), `renderInstSankey` (`sankeyInstFlow`), `filtrarCitas` + `filtrarCitasCat` (`citasGrid`), `renderRSA` (`rsaContainer`, `window.rsaActores`), métricas ARS (`snaMetricsInst`, l. 42204). Datos: `INST_SNA_DIRS` y el Sankey (l. 29437-29678) |
| `nna` | `renderNNA` (`nnaGrid`, `chartNNA`), `renderNNAAge`, `renderNNAPartic`, `renderSurveyChart` (`chartSurvey`). Datos: `NNA_DIAG`, `SURVEY_CIU`. En `POR_VISTA['nna']` |
| `sociedad-civil` | `switchSCTab` (6 paneles `sc-panel-*`), `initSocCivMap` (Leaflet `mapSC`, filtros y leyenda; declarado en l. 48156), `renderSCDistAndCrono`, `renderSCFoda`, `renderSCCruce`, `renderSNAGraph` (D3, `snaGraphContainer`), `renderRSASoc` (`rsaContainerSoc`, `window.rsaActoresSoc`), métricas (`snaMetricsSoc`), y en `POR_VISTA`: `renderTopTemas`, `renderSlopeAdNNA`, `renderDistribTematica`, `renderActoresHeatmap`. Datos: `SC_ORGS`, `SC_FAMILIAS`, `SC_SNA_ACTORS`, `SC_SNA_THEMES`, `PRIOR_CIU`, `INFRA_DEF`, `SALUD_DEF`, `PRIOR_NNA`, `DEPTOS` (compartido con `gestion`) |
| `voz` | En `POR_VISTA`: `renderParticipStats`, `renderRatingGrid`, `renderPriorBars` (`IntersectionObserver`), `renderServicios`, `renderInfraChart`, `renderPriorComp`, `renderEmergencia`, `renderSaludChart`, `renderParticDemo`, `renderFunnel`, `renderFODAEntrev` (`fodaStats`, `fodaGrid`, `fodaQuotes`, `chartFodaRadar`, `chartFodaBar`). Bloque inyectado de hallazgos (l. 45087-45113, busca `#voz`). Datos: `PRIOR_CIU`, `PRIOR_NNA`, `EVAL_SERV`, `INFRA_DEF`, `SALUD_DEF`, `EMERGENCIA`, `PARTICIPA`, `FODA_STATS`, `FODA_DATA`, `FODA_QUOTES`, `FODA_RADAR_DATA` |
| `suenos` | `renderTagCloud` (`tagCloud`, `SUENOS`), `renderWordCloud` (`canvasWordCloud`, `wcTooltip`, `WORDCLOUD_WORDS`), `renderSNA` (`canvasSNA`), las dos últimas en `MIDEN_CONTENEDOR`; `renderTestimonios` + `testPrev`/`testNext`/`testGoTo`/`testTogglePausa` (`testimoniosGrid`, corre en el arranque, l. 28948) |
| `voz-institucional` | `renderVozInstitucional` (`vozNudosGrid`, `vozCapaTabla`, `vozNnaGrid`). Datos: `VOZ_NUDOS`, `VOZ_CAPA`, `VOZ_NNA` (l. ~27243-27262). En `POR_VISTA` |
| `galeria` | `renderGaleria` (`galeriaGrid`, `galeriaCounter`, corre en el arranque), `openLightbox` (lightbox global), nota de procedencia inyectada (l. ~46283, busca `#galeria`). Datos: `GALERIA_FOTOS` |
| `encuesta` | `renderMiniSurvey`, `fetchSurveyVotes`, `showSurveyResults`, `startSurveyAutoRefresh` (cada 30 s), `refreshSurveyNow` (`miniSurvey`, `BACKEND_URL` de Google Apps Script, `localStorage` `pladeco-survey*`) |
| `participa` | `subscribeNewsletter` (`newsletterForm`), `submitReport` (`repForm`), `renderCalendar` (`calList`, `CAL_EVENTS`), pestañas internas de canales |
| `presupuesto-participativo` | Ninguna (HTML estático) |

Orden de implementación sugerido: V4 y V2 (bajos) → V0 → V3 → V1. Antes de mover nada, agregar al registro los
casos [N] de 4.1 y 4.3, para que la reorganización no se lea como si los resolviera.
