# Grupo E · El plan

Propuesta de reorganización (no implementada). Rama `mejora-visual`, v45.387, 08-12-2026. Solo lectura de
`index.html`; los números de línea corresponden a esta versión. Palabras «antes» según
`inventario-vistas.tsv`; las de «después» son estimaciones (±20 %) medidas sobre el texto de cada bloque.

Vistas del grupo (14 · 19.283 palabras): `contexto` (418), `mvv` (443), `comparador-instrumentos` (2.898),
`foda` (1.367), `prospectiva` (1.122), `matriz` (2.917), `coherencia` (1.271), `erd` (1.294), `ods-sec` (668),
`gestion` (2.201), `visualizaciones-avanzadas` (1.259), `argumentario` (2.060), `decisiones` (907),
`trazabilidad` (458).

---

## 1. Qué hay hoy

| Vista (cap.) | Pregunta y público | Bloques | Se repite con |
|---|---|---|---|
| `mvv` (I) | ¿Qué propósito y qué imagen de futuro tiene el municipio? Vecinos. | Misión, visión, principios (3 tarjetas con foto), imagen objetivo 2035, fuente. Visor de fotos. | La fuente repite «472 vecinos, 95 organizaciones, 21 unidades vecinales» (también en `historia` y capítulo IV). El asistente repite misión/visión (línea 31032). |
| `contexto` (I) | ¿Qué es un PLADECO y cómo se hizo este? Vecinos y Concejo. | Artículos de la Ley 18.695, 4 pasos de metodología, tarjeta «4 fuentes de información» (imagen), párrafo de legitimación, 4 pilares, fuente. | Las 4 fuentes y la metodología se repiten en `metodologia` (grupo F). |
| `comparador-instrumentos` (I) | ¿Qué cambia entre el plan 2019-2031 y el 2025-2035, y por qué hacer uno nuevo? Concejo y técnico. | Duelo de fichas, 4 cifras (39 variables, 3 dimensiones, 228 páginas, 4 estados), tabla «Fundamentos» (6 filas), matriz filtrable de 39 variables, gráfico de balance 8/32 → 32/32, «En síntesis · cuatro razones». | «Cuatro razones» y «Fundamentos» repiten la justificación de `argumentario` (ventana 2025-2026, ERD como llave de financiamiento, Censo 2024). Ver también el «Comparador longitudinal» de `argumentario`, que trata el mismo plan anterior con otro nombre y otra cifra. |
| `foda` (V) | ¿Qué funciona, qué falta y qué riesgos enfrenta Rengo? Concejo y técnico. | Buscador y filtro, 80 elementos (20 F, 30 D, 15 O, 15 A), 4 estrategias cruzadas (FO, FA, DO, DA), lectura, mirada de género, fuentes. | Las mismas cifras reaparecen como «argumentos» (`argumentario`), «condición actual» de las cadenas causales (`matriz`) y «lecturas» (`resumen`). |
| `prospectiva` (V) | ¿Cómo podría estar Rengo en 2035 según lo que se decida hoy? Concejo. | 4 pestañas de variable, gráfico de 3 escenarios, ficha, tabla, nota metodológica. | Línea base ICT (48/100) distinta de la que usan `decisiones`, `matriz` y `resumen` (47/100). |
| `matriz` (V) | ¿Cómo se organiza el plan en ejes, objetivos y acciones? Todos; es la vista más enlazada del grupo. | Mapa de articulación «6 ejes ↔ 6 decisiones»; 4 pestañas (tabla de ejes, 225 políticas, red SNA, Sankey); 6 cadenas causales (`#teoria-cambio`). | El mapa de articulación duplica `decisiones` y alimenta `trazabilidad`. Las cadenas causales repiten cifras del FODA y de `decisiones` (6,28 % vs 13,89 %, 38 % → ≥45 %, ICT 47/100). |
| `coherencia` (V) | ¿Cómo se refuerzan o tensionan las acciones entre sí? Técnico. | Matriz de sinergia 6×6 (15 pares), 4 tipos de acción (5 ejemplos c/u), 10 dependencias críticas, 3 secuencias recomendadas. | Usa códigos E1-E6 con otra taxonomía de ejes (ver §4). Comparte con `trazabilidad` la pregunta «cómo se conecta el plan». |
| `erd` (V) | ¿Cómo se alinea el plan con la estrategia regional? Concejo y técnico. | Tabla 4 agendas → 6 ejes (42/68/54/61 acciones), imagen objetivo regional, pestañas 10 deliberaciones / 4 agendas / articulación, cascada ERD → PLADECO, oportunidad financiera, tabla de dependencias supracomunales (`#dependencias-supra`, 12 carteras). | «13 articulaciones de nivel alto», «~$1.200M anuales no captados» y «único PACCC de Cachapoal» se repiten en `argumentario`, `decisiones`, `resumen` y FODA (O5). |
| `ods-sec` (V) | ¿Con qué ODS se conecta el plan? Vecinos y técnico. | Tablero de 17 ODS (derivado de `_POL`), mapa de calor eje × ODS, gráfico «Multi-cobertura», gráfico de brechas. | «16 de 17 ODS» se repite en `resumen`, `viz`, `graficos`, asistente; `matriz` dice «17 ODS articulados». |
| `gestion` (V) | ¿Quién hará cada acción, con qué recursos y en qué plazo? Concejo y técnico. | 3 cifras de plazo (112/91/22), 4 gráficos (plazo × eje, financiamiento, inclusión, departamentos) y un documento de recomendación SECPLAC (autores, 4 estudios, marco legal, experiencias Santiago y Chillán, 5 instrumentos, participación, SMART, bibliografía APA). | Las cifras 112/91/22 y sus períodos se repiten idénticas en `visualizaciones-avanzadas`. El documento de recomendación ocupa 1.891 de las ~2.000 palabras de la vista. |
| `visualizaciones-avanzadas` (V) | ¿En qué orden se despliegan las acciones? Concejo. | 3 horizontes (corto 2025-2028, mediano 2028-2032, largo 2032-2035), 3 hitos de control, hoja de ruta institucional 2026-2028 (3 horizontes, 18 hitos), matriz urgencia × impacto «4 decisiones estratégicas prioritarias». | Plazos de `gestion`. Los hitos (Ley Karin, COSOC, Código de Ética, tablero de 10 indicadores, PACCC, unidad de formulación) se repiten dos veces en la misma vista y otra en `decisiones`. «4 decisiones» choca de nombre con las «6 decisiones» de `decisiones`. |
| `argumentario` (V) | ¿Por qué el plan propone lo que propone? Concejo. | 4 cifras (40+ entrevistas, 21 UV, 4.036 NNA, 1.182 proyectos BIP), «La ventana 2025-2026 no se repite» (4 factores), 18 argumentos con citas, 2 gráficos (peso relativo, dimensiones), comparador longitudinal (`#comparador-pladeco`: cumplimiento por eje y tabla «6 lecciones → 6 decisiones»). | Comparador longitudinal duplica el tema de `comparador-instrumentos`; tabla de lecciones duplica `decisiones`; argumentos 16-18 duplican las lecturas 1 y 3 de `resumen`. |
| `decisiones` (V) | ¿Qué elige el plan, qué descarta y cómo se medirá? Concejo. | 6 tarjetas (elige, descarta, por qué, indicador), nota de reversibilidad, fuente, enlaces a piezas del plan. | Mismas 6 decisiones en el mapa de `matriz`, en la tabla de lecciones de `argumentario` y en `trazabilidad.decisiones` (línea 41213). |
| `trazabilidad` (V) | ¿Cómo se conecta un dato del diagnóstico con una meta? Concejo y técnico. | Selector de eje y recorrido diagnóstico → decisión → eje → acciones → metas (render JS). | Reutiliza el mapa de articulación de `matriz` y las 6 decisiones. |

**Diagnóstico del grupo.** Hay un solo relato («por qué hay un plan nuevo, qué decide, qué hace y cómo se
conecta») contado cinco veces con cifras propias: `comparador-instrumentos` (cuatro razones),
`argumentario` (18 argumentos y ventana), `decisiones` (6 decisiones), `coherencia`/`trazabilidad` (cómo se
conecta) y `resumen` (4 lecturas, grupo A). Las 6 decisiones aparecen en tres tablas distintas. Dos vistas
hablan del plan anterior con nombre y período distintos. Dos vistas repiten los mismos plazos.

---

## 2. Propuesta

**De 14 vistas a 8.** Recorrido lógico: *qué es* → *por qué* → *de dónde partimos* → *qué decide* → *qué hace* →
*cómo se conecta por dentro* → *cómo se conecta con la región y el mundo* → *cómo se pone en marcha*. Se
conservan como anfitrionas las vistas con más enlaces entrantes (`matriz`, `decisiones`, `trazabilidad`,
`argumentario`), de modo que la mayoría de los `#id` actuales no cambian.

Reparto por capítulo de la estructura de llegada (§5 del prompt):

- **El PLADECO (#1):** E1.
- **El plan (#5):** E2 a E7.
- **Cómo se cumple (#6):** E8 (coordinar con grupos A y F, que reciben `poa`, `semaforo`, `financiamiento`).

Diferencia con §5: `comparador-instrumentos` sale de «El PLADECO» y entra a «El plan» como pestaña de E2,
porque su contenido es justificación del plan nuevo y es donde se concentra la duplicación.

### E1 · `#contexto` — «Qué es el PLADECO»

- **Reúne:** `contexto` + `mvv`.
- **Pregunta:** ¿Qué es este plan, qué exige la ley y qué Rengo quiere lograr al 2035?
- **Bloques (orden):** 1) Esta sección en breve (molde nuevo: esta vista no tiene entrada en
  `MOLDE_SECCIONES`). 2) Qué es un PLADECO (párrafo de cabecera). 3) Misión, visión y principios (3 tarjetas;
  el bloque conserva `id="mvv"`). 4) Imagen objetivo 2035. 5) Cómo se construyó: 4 fuentes de información
  (tarjeta), con enlace a `metodologia`. 6) Fuentes (las dos `sec-fuente` actuales, unidas sin recortar).
- **Visible:** cabecera, tarjetas de misión, visión y principios (texto principal), imagen objetivo, lista
  de las 4 fuentes con su cifra.
- **Ver detalle:** artículos de la Ley 18.695, metodología en 4 pasos, párrafo de legitimación, 4 pilares,
  descripción larga de cada fuente, pastillas de valores.
- **Palabras visibles:** 861 → ~450.

### E2 · `#argumentario` — «Por qué un nuevo plan»

- **Reúne:** `argumentario` + `comparador-instrumentos`.
- **Pregunta:** ¿Por qué Rengo necesita este plan ahora y qué cambia frente al anterior?
- **Pestañas:**
  1. **Razones** (por defecto): 4 cifras de cabecera, «La ventana 2025-2026 no se repite» (4 factores), los
     18 argumentos como lista de títulos con su línea de datos; cuerpo y citas en «Ver detalle». Los gráficos
     «Peso relativo» y «Dimensiones del diagnóstico» pasan a «Ver detalle» con una nota: sus valores
     (`renderArgPeso`, `renderArgDim`, líneas 24383-24402) están escritos a mano y la vista no declara cómo se
     calcularon.
  2. **Qué cambia frente al plan anterior** (`id="comparador-instrumentos"` en el panel): duelo de fichas,
     4 cifras, «En síntesis · cuatro razones» visibles; tabla «Fundamentos» y matriz de 39 variables en
     «Ver detalle»; gráfico de balance visible.
  3. **Lecciones del plan anterior** (`id="comparador-pladeco"`): cumplimiento por eje (6 cifras) y su
     lectura. La tabla «6 lecciones → 6 decisiones» se traslada a E4. Mientras SECPLAC no resuelva
     `cumplimiento-plan-anterior`, esta pestaña muestra junto a las cifras el aviso de que el período y el
     porcentaje difieren de la pestaña 2 (ver §4), sin cambiar ninguno.
- **Palabras visibles:** 4.958 → ~900.

### E3 · `#foda` — «Punto de partida y futuros posibles»

- **Reúne:** `foda` + `prospectiva`.
- **Pregunta:** ¿Con qué fortalezas y problemas parte Rengo, y adónde puede llegar en 2035?
- **Pestañas:**
  1. **FODA** (por defecto): conteo por cuadrante (20/30/15/15), las 4 estrategias cruzadas y la lectura,
     visibles. Los 80 elementos quedan con su buscador y filtro, plegados por cuadrante («Ver los 20
     elementos»). Mirada de género visible.
  2. **Escenarios 2035** (`id="prospectiva"` en el panel): sin cambios internos; el aviso «estimaciones
     metodológicas, no valores oficiales» va arriba del gráfico.
- **Palabras visibles:** 2.489 → ~600.

### E4 · `#decisiones` — «Qué decide el plan»

- **Reúne:** `decisiones` + mapa de articulación de `matriz` + tabla de lecciones de `argumentario`.
- **Pregunta:** ¿Qué elige el plan, qué descarta, de qué lección viene cada decisión, en qué ejes actúa y
  cómo se medirá?
- **Bloques:** 1) Molde. 2) **Una sola tabla de las 6 decisiones** con columnas: decisión (elige) · lección
  del plan anterior que la origina (desde `#comparador-pladeco`) · ejes donde es principal o apoyo (desde el
  mapa de articulación, con su nota de nomenclatura intacta) · indicador. 3) Tarjetas actuales en
  «Ver detalle» (descarta, por qué). 4) Nota de reversibilidad. 5) Enlaces a piezas del plan.
- **Efecto:** las 6 decisiones dejan de aparecer en tres tablas. El mapa de articulación conserva su id
  (`mdaNota`) y se le da `id="mapa-articulacion"`.
- **Palabras visibles:** 907 + 326 (mapa) + ~150 (tabla de lecciones) → ~600.

### E5 · `#matriz` — «Ejes, objetivos y acciones»

- **Reúne:** `matriz` sin el mapa de articulación (que pasa a E4).
- **Pregunta:** ¿Qué hará el plan, organizado en ejes, objetivos y acciones?
- **Bloques:** 1) Molde (6 · 27 · 225; agregar 32 con su rótulo «OE de imagen municipal», como pide
  `objetivos-32-27`). 2) Pestañas actuales: Tabla de ejes · 225 políticas · Red · Sankey · **Lógica por eje**
  (nueva pestaña con las 6 cadenas causales, conserva `id="teoria-cambio"`).
- **Visible en la pestaña Tabla:** por eje solo número, nombre (sin renombrar), acciones, % y ODS; las
  columnas de OE de imagen, OE internos y objetivos específicos en «Ver detalle» por fila.
- **Palabras visibles:** 2.917 → ~900.

### E6 · `#trazabilidad` — «Cómo se conecta el plan por dentro»

- **Reúne:** `trazabilidad` + `coherencia`.
- **Pregunta:** ¿Cómo un dato del diagnóstico llega a una meta, y qué acciones dependen de otras?
- **Pestañas:** 1) **Recorrido por eje** (por defecto; trazabilidad actual). 2) **Coherencia interna**
  (`id="coherencia"` en el panel): matriz de sinergia y caso crítico visibles; tipología, 10 dependencias y
  secuencias en «Ver detalle». Nota de transparencia visible.
- **Palabras visibles:** 1.729 → ~500.

### E7 · `#erd` — «Cómo se alinea con la región y el mundo»

- **Reúne:** `erd` + `ods-sec`.
- **Pregunta:** ¿Qué relación tiene el plan con la estrategia regional y con los ODS, y qué depende de
  actores externos?
- **Pestañas:** 1) **Estrategia regional** (por defecto): resolución y cifras de la ERD, cascada ERD → ejes,
  oportunidad financiera visibles; imagen objetivo regional, 10 deliberaciones y 4 agendas en «Ver detalle».
  2) **Objetivos de Desarrollo Sostenible** (`id="ods-sec"` en el panel): tablero de 17 ODS visible; mapa de
  calor, multi-cobertura y brechas en «Ver detalle» (ver riesgo R3 antes de mostrarlos). 3) **Lo que
  depende de otros** (`id="dependencias-supra"`): tabla de 12 carteras.
- **Palabras visibles:** 1.962 → ~600.

### E8 · `#gestion` — «Cómo se pone en marcha» (capítulo «Cómo se cumple»)

- **Reúne:** `gestion` + `visualizaciones-avanzadas`.
- **Pregunta:** ¿En qué orden, con quién y con qué recursos se ejecutan las 225 acciones?
- **Pestañas:** 1) **Horizontes** (por defecto): 3 horizontes con 112/91/22 (una sola vez; hoy dos vistas los
  repiten), hitos de control, gráfico plazo × eje. 2) **Agenda de arranque 2026-2028**: hoja de ruta (18 hitos)
  y matriz urgencia × impacto, renombrada en su subtítulo como «prioridades de arranque» para no confundirla
  con las 6 decisiones de E4 (solo el rótulo; las 4 prioridades y su contenido no cambian). 3) **Quién y con
  qué**: gráficos de financiamiento, inclusión y departamentos. 4) **Propuesta de ejecución SECPLAC** (en
  «Ver detalle» o anexo): el documento completo con autores, estudios, marco legal, experiencias, instrumentos,
  SMART y bibliografía; queda marcado «borrador sujeto a validación», como hoy.
- **Palabras visibles:** 3.460 → ~900.

### Resumen de cifras

| | Vistas | Palabras visibles |
|---|---|---|
| Hoy | 14 | 19.283 |
| Propuesta | 8 | ~5.450 (−72 %) |

El texto total no baja: todo lo que deja de estar visible pasa a pestañas o a «Ver detalle». Única
excepción posible: los encabezados e introducciones de las vistas absorbidas, que no contienen cifras y se
reemplazan por la cabecera de la vista anfitriona. Para el resto del equipo: `resumen` (grupo A) debería
enlazar a E2 y E4 en vez de repetir sus cifras, y `faq-concejo` puede apuntar a E4 y E8.

---

## 3. Tabla de redirecciones

El motor de vistas ya resuelve cualquier `id` interior: `go()` busca el elemento y `viewOf()` sube hasta su
vista (líneas 40378-40388). Por eso basta con que la sección absorbida conserve su `id` en el panel o bloque
nuevo. Para abrir una pestaña hace falta registrar `window.__pvSub[anfitriona]` (mismo patrón que
`__pvSub.matriz`, línea 34626) y un pequeño alias `id antiguo → subestado` que se aplique antes de mostrar.

| `#id` antiguo | `#id` nuevo | Destino |
|---|---|---|
| `#contexto` | `#contexto` | sin cambio |
| `#mvv` | `#contexto` | bloque «Misión, visión y principios» (`id="mvv"`) |
| `#argumentario` | `#argumentario` | sin cambio (pestaña «Razones») |
| `#comparador-instrumentos` | `#argumentario/plan-anterior` | pestaña «Qué cambia frente al plan anterior» |
| `#comparador-pladeco` | `#argumentario/lecciones` | pestaña «Lecciones del plan anterior» |
| `#foda` | `#foda` | sin cambio (pestaña «FODA») |
| `#prospectiva` | `#foda/escenarios` | pestaña «Escenarios 2035» |
| `#decisiones` | `#decisiones` | sin cambio |
| (mapa de articulación, sin id) | `#decisiones` | bloque `#mapa-articulacion` dentro de la tabla única |
| `#matriz`, `#matriz/ejeN` | `#matriz`, `#matriz/ejeN` | sin cambio |
| `#teoria-cambio` | `#matriz/logica` | pestaña «Lógica por eje» |
| `#trazabilidad` | `#trazabilidad` | sin cambio |
| `#coherencia` | `#trazabilidad/coherencia` | pestaña «Coherencia interna» |
| `#erd` | `#erd` | sin cambio |
| `#ods-sec` | `#erd/ods` | pestaña «Objetivos de Desarrollo Sostenible» |
| `#dependencias-supra` | `#erd/dependencias` | pestaña «Lo que depende de otros» |
| `#gestion` | `#gestion` | sin cambio (pestaña «Horizontes») |
| `#visualizaciones-avanzadas` | `#gestion/horizontes` | pestaña «Horizontes» |
| `#grTitle` (en `gestion`) | `#gestion/propuesta` | pestaña «Propuesta de ejecución SECPLAC» |

Enlaces internos que hay que revisar (conteo de `#id` en el archivo, incluye CSS): `matriz` 87,
`trazabilidad` 31, `ods-sec` 28, `decisiones` 27, `foda` 10, `erd` 8, `argumentario` 7. Los selectores CSS
con `#comparador-instrumentos`, `#ods-sec`, `#coherencia`, `#prospectiva` siguen funcionando si el `id` se
mantiene en el panel.

---

## 4. Riesgos y dudas

### 4.1 Conteos pedidos: verificación

Recuento propio sobre `_POL` (línea 34551): 225 filas; por eje 58/18/14/53/32/50; plazo C 112 / M 91 / L 22;
27 códigos OE distintos; 16 ODS distintos (falta el 14); 563 vínculos acción-ODS (2,50 por acción).

| Conteo | Coincide en | No coincide |
|---|---|---|
| 6 ejes | todas las vistas del grupo | los **nombres y el orden** no (ver 4.2) |
| 27 objetivos internos | `matriz` (cabecera, totales, Sankey), molde, `_POL` | `gestion`, fuente al pie: «225 acciones distribuidas en 6 ejes, 32 objetivos estratégicos» (sin decir cuáles); el asistente dice «32 Objetivos» (línea 31032). Ya cubierto por `objetivos-32-27`. |
| 32 objetivos de imagen | `matriz`: 13+4+1+10+4 = 32 (Eje 5 «transversal») | — |
| 225 acciones | `matriz`, `gestion`, `visualizaciones-avanzadas`, `coherencia`, `erd`, `ods-sec`, `_POL` | `decisiones`: «200 políticas concretas» y «Cada una de las 200 políticas»; `resumen`: «200 políticas concretas». Ya registrado (`acciones-200-225`). |
| 16 ODS | `ods-sec` (cabecera, tablero), `_POL`, molde, `resumen`, `viz` | `matriz`, fila de totales: «17 ODS articulados» (línea 16141); asistente: «15 de 17 ODS» (línea 31032) y «Alineación con 17 ODS» (línea 31035). **Nuevo.** |
| Horizontes | `gestion` y `visualizaciones-avanzadas`: corto 2025-2028, mediano 2028-2032, largo 2032-2035; `coherencia`: «Corto (2025-2028)» | `comparador-instrumentos`, variable «¿Temporalidad para su ejecución?» (línea 8769): corto 2026-2027, mediano 2028-2031, largo 2032-2035. POA (`anioSug`, línea 41072) y asistente (línea 41900): 2026-2028, 2029-2031, 2032-2035. Divisor del capítulo V: «entre 2026 y 2035». **Nuevo** como discrepancia de cortes; el inicio 2025/2026 ya está en `horizonte-2025-2026`. |
| 112/91/22 | `gestion`, `visualizaciones-avanzadas`, `_POL`; el gráfico plazo × eje suma 58/18/14/53/32/50 | — |

### 4.2 Otras cifras que no coinciden (nuevas salvo indicación)

1. **ODS en la propia `ods-sec`.** Cabecera y tablero: 16 de 17 ODS (derivado de `_POL[15]`). Mapa de calor,
   «Multi-cobertura» y «Brechas» usan `ODS_HEAT`/`ODS_IDS` (líneas 23618-23626), con solo 13 ODS (1-11, 13,
   16): el gráfico de brechas marcaría como no cubiertos el 12, 14, 15 y 17. El subtítulo dice «563
   contribuciones totales», pero el gráfico suma 225 (una sola ODS por acción).
2. **Acciones por eje en `erd`.** Tabla «4 agendas → 6 ejes»: 42 + 68 + 54 + 61 = 225, con ejes que no
   existen en la matriz («Eje 1 Desarrollo Económico, Empleo y Capacitación», «Eje 2 Inclusión Digital»,
   «Eje 3 Cuidados, Bienestar», «Eje 5 Servicios Básicos, Infraestructura Rural y MA»). `matriz`: Eje 2
   Económico 18, Eje 1 Social 58. Además, la misma vista numera las agendas de dos formas: A1 «Desarrollo
   Productivo Inclusivo» … A4 «Modernización del Estado» en la tabla, y 1 «Desarrollo Humano» … 4 «Desarrollo
   Económico» en la pestaña de agendas.
3. **Taxonomías de ejes no inventariadas.** `coherencia` usa E1-E6 con el orden de la tabla ERD (E5 = APR,
   áreas verdes, mascotas; E3 = Chile Cuida, festival cultural; E1 = polo agroindustrial; E2 = fibra óptica),
   y su «caso crítico» dice «Eje 4 (Densificación) × Eje 5 (Áreas verdes)», cuando en `matriz` el Eje 5 es
   Seguridad. La tabla de dependencias de `erd` asigna «Embalse El Bollenar» al eje 3, «Transición SLEP» al 5
   y «Plan Comunal de Seguridad» al 6. Ninguna de estas variantes figura en `docs/inventario-nombres-ejes.md`;
   conviene sumarlas al registro `ejes-nomenclatura` (sin renombrar nada).
4. **`trazabilidad` hereda el desfase del mapa de articulación.** `trazabilidad.ejeDecision` se transcribió
   «verbatim» del mapa (línea 41206) y lo aplica por número a la taxonomía de `_POL`. El mapa asigna «D03
   Inversión por brecha» a su Eje 3 «Ordenamiento Territorial» y «D06 Beneficiario nombrado (NNA, jóvenes)
   + MINEDUC/INJUV» a su Eje 5 «Cultura»; por número, eso cae en Educación y en Seguridad. El mapa ya advierte
   la diferencia de nombres (`taxonomia-ejes`), pero no el efecto sobre el recorrido.
5. **ICT promedio.** `decisiones`, `matriz` (cadena Eje 03), `resumen` e `ict-espacios-publicos`: 47/100.
   `prospectiva` (línea base, «catastro abril 2026, 65 puntos»): 48/100.
6. **Meta IIGAM, tres formulaciones.** `matriz` Eje 6: «IIGAM 57 % → 80 %». `visualizaciones-avanzadas`,
   hoja de ruta H3: «meta ≤10/33 regional». La misma vista, matriz ejecutiva: «de posición 15 a top 7 en
   O'Higgins». (El nombre del índice ya está en `iigam-nombre`; la meta no.)
7. **Captación de fondos externos.** `decisiones` D01 y `matriz` Eje 6: «≥10 % en 4 años».
   `visualizaciones-avanzadas` H3 (abril 2027-abril 2028): «≥9 %». Puede ser un hito intermedio; la vista no
   lo dice.
8. **Identidad local débil.** `foda` D22 y A15, `matriz` (cadena Eje 05): 66 %. `argumentario`, argumento 5:
   «56 % la califica de "débil" o "muy débil"» (encuesta n=119).
9. **Encuesta ciudadana.** `contexto`, tarjeta de fuentes: «2.096 respuestas». `foda` (fuentes), molde y
   `comparador-instrumentos`: n=119. El registro `participacion-totales` no lista 2.096.
10. **Cumplimiento del plan anterior, dentro de `argumentario`.** Argumento 6: «se cumplió solo en un 40 %»;
    comparador longitudinal de la misma vista: «cerca del 52 %». Ya registrado (`cumplimiento-plan-anterior`),
    igual que el nombre «PLADECO 2015-2024» frente a «2019-2031» de `comparador-instrumentos`. La fusión E2
    pone ambas lecturas lado a lado: es la razón para mostrar el aviso en la pestaña 3.
11. **Entrevistas.** `argumentario`: «40+ entrevistas» (cifra de cabecera) y «Diagnóstico institucional 115
    entrevistas» (fuente); `decisiones` D05 y `foda`: «120+ entrevistas». Ya registrado
    (`participacion-totales`).
12. **Organizaciones.** `mvv` (pie de foto y fuente): «95 organizaciones»; mapa de `sociedad-civil`: 89
    georreferenciadas. Toca al grupo D; anotar solo si no está.
13. **Aprobación.** `visualizaciones-avanzadas`: hito «Jun 2026 · Aprobación del Plan» junto a «sin
    constancia de aprobación registrada». Ya registrado (`aprobacion-fecha-prevista`, `estado-instrumento`).
14. **ERD.** FODA O5: «ERD O'Higgins 2030»; `erd`: ERD 2024-2036. Además `sna` (`renderERD`, línea 24479)
    grafica 7 «dimensiones ERD» con valores 38/28/22/35/18/14/12 que no son las 4 agendas ni las 10
    deliberaciones de `erd`.
15. **Cifra sin respaldo visible en `coherencia`.** «El 78 % de las acciones dependen del fortalecimiento de
    SECPLAC y de la actualización del PRC». Las dos dependencias de la tabla A3 bloquean ~45 y ~22 acciones
    (~67 de 225). La vista no explica el cálculo del 78 %.

Todo lo anterior va a `window.discrepanciasDatos` como «por validar»; ninguna cifra se cambia.

### 4.3 Datos que podrían perderse al mover HTML

- Contenido pintado por JavaScript que el inventario cuenta pero no está en el HTML: matriz de 39 variables
  (`comparador-instrumentos`), 18 argumentos (`argumentario`), escenarios (`prospectiva`), coherencia,
  tablero ODS, recorrido de trazabilidad, tablas de `matriz`. Si el contenedor cambia de `id`, el render
  sale sin aviso (casi todos hacen `if(!host) return`).
- El molde valida que sus cifras aparezcan en el texto de la sección; al fusionar, las cifras de la vista
  absorbida deben quedar dentro de la anfitriona o el molde las oculta en silencio
  (`sistemaGrafico.moldeAvisos`).
- `matriz` tiene `data-pv-memoria` (recuerda el desplazamiento) y `__pvSub.matriz`; no se deben duplicar al
  agregar la pestaña «Lógica por eje».
- El índice de búsqueda y el catálogo de accesos (líneas 30531-30570) listan `ods-sec`, `prospectiva`,
  `comparador-instrumentos`, `gestion`; seguirán funcionando por el id interior, pero el título mostrado será
  el de la vista anfitriona.

### 4.4 Decisiones que necesita el municipio

1. Cifra oficial de acciones (200 o 225) y de ODS (16 o 17) antes de fusionar, porque E4 y E5 quedarían
   mostrando ambas en la misma pantalla.
2. Cortes oficiales de los horizontes (2025-2028/2028-2032/2032-2035, 2026-2027/2028-2031/2032-2035 o
   2026-2028/2029-2031/2032-2035).
3. Lista oficial de ejes (pendiente SECPLAC). La tabla única de E4 junta el mapa de articulación con la
   matriz: sin la lista, la columna «ejes» seguirá mostrando la nota de nomenclatura.
4. Si la «Propuesta de ejecución SECPLAC» (`gestion`) se publica como vista o como anexo descargable. Hoy es
   un borrador con correos personales de los autores a la vista; conviene confirmar que deben seguir
   publicados.
5. Si la matriz urgencia × impacto puede llamarse «prioridades de arranque» para no competir con las
   «6 decisiones».
6. Si `comparador-instrumentos` puede salir del capítulo I (propuesta) o se queda allí (§5).

---

## 5. Esfuerzo de implementación y funciones JS

| Vista nueva | Esfuerzo | Funciones y datos de los que depende |
|---|---|---|
| E1 `contexto` (+`mvv`) | Bajo | `openMvvViewer(0-4)` (línea 25051, índices fijos de imagen); sin gráficos. Falta entrada en `MOLDE_SECCIONES`. |
| E2 `argumentario` (+`comparador-instrumentos`) | Medio | `renderArgumentario` (24364, en TIER 1, línea 28951) con `ARGUMENTOS` (22658) y `ARG_QUOTES`; `renderArgPeso`, `renderArgDim` (perezosas por `POR_VISTA['argumentario']`, línea 39991); IIFE del comparador (8800-8862: `render()` → `#ciBody`, `#ciBuscar`, `#ciCount`, gráfico `#ciChart`, `versionInfo.estadoInstrumento`). Gráficos en pestaña oculta: llamar `chart.resize()` al mostrarla. Nuevo `__pvSub.argumentario`. |
| E3 `foda` (+`prospectiva`) | Bajo-medio | `filterFODA`, `filterFODAType` (24608-24640); IIFE de prospectiva (15505-15640: `renderTabs`, gráfico `#prospChart`, objeto `ESCENARIOS`; sale si no existe `#prospectiva`). Nuevo `__pvSub.foda`. |
| E4 `decisiones` (+mapa, +lecciones) | Medio | Sin render propio; `trazabilidad.decisiones` y `ejeDecision` (41197+) citan el mapa «publicado en #matriz»: actualizar el comentario y el enlace. `notasSeccion['decisiones']`. Construir la tabla única a mano en HTML (sin datos nuevos). |
| E5 `matriz` | Medio | `switchMeTab` (34533), `renderPol` (34645), `filterPol`, `searchPol`, `limpiarPol`, `initMeSNA` (34772), `initMeSankey` (34930), `loadD3AndInit`, `meSnaFilter`, `meSankeyFilter`, `meSnaToggleT`, `__pvSub.matriz` (34626), `_polUrl`, descarga CSV (43744+). Agregar la pestaña `logica` a `switchMeTab` y a `__pvSub.matriz.aplicar`. |
| E6 `trazabilidad` (+`coherencia`) | Bajo-medio | IIFE de trazabilidad (41197; usa `_POL`, `METAS_SEG`, `EJES`, `notasSeccion`, `POA_META_LINK`); `renderCoherencia` (27194) con `COH_*` (27130-27193), perezosa por `POR_VISTA['coherencia']`: mover esa clave a `trazabilidad`. Nuevo `__pvSub.trazabilidad`. |
| E7 `erd` (+`ods-sec`) | Medio | Pestañas `.erd-tab` (CSS 5607); IIFE del tablero ODS (41794, `mapaODS`, `_POL[15]`); `renderODSHeatmap`, `renderODSMulti`, `renderODSGap` (23769-23816) con `ODS_HEAT`, `ODS_IDS`, perezosas por `POR_VISTA['ods-sec']`: mover a `erd`. Nuevo `__pvSub.erd`. |
| E8 `gestion` (+`visualizaciones-avanzadas`) | Medio | `renderGestionKPIs` (24167, TIER 1); `renderPlazoEje`, `renderFinanc`, `renderInclusion2`, `renderDeptos` (24173-24226) con `PLAZO_ACC`, `FINANC_ACC`, `INCL_EJES`, `DEPTOS`, perezosas por `POR_VISTA['gestion']`; `visualizaciones-avanzadas` es HTML estático con CSS propio (16993-17047). Nuevo `__pvSub.gestion`. |

Transversal (todas): mover las entradas de `MOLDE_SECCIONES`, `notasSeccion` y `SEC_EMOJI` (línea 7317) de
la vista absorbida a la anfitriona sin perder cifras ni fuentes; revisar `POR_VISTA` (39989-40014), que
dibuja los gráficos según el id de la **vista** activa: una clave que quede apuntando a un id interior ya no
se dispara. Comprobar en 375 y 1440 px que los gráficos dentro de pestañas ocultas se redimensionan al
abrirse.

**Esfuerzo total del grupo:** medio. Lo más delicado es E5 (estado de pestañas, D3 diferido y dirección
`#matriz/ejeN`) y el cambio de claves en `POR_VISTA`.
