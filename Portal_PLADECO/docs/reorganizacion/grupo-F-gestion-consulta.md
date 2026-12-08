# Grupo F · Gestión, dinero, gobernanza y consulta

Propuesta de reorganización (no implementada). Rama `mejora-visual`, `index.html` de 49.437 líneas, revisado el
08-12-2026. Todas las cifras citadas vienen del código del portal, con la vista donde aparecen. Las palabras «antes»
son las del inventario (`inventario-vistas.tsv`); las de «después» son estimaciones que hay que volver a medir con
el mismo script una vez implementado.

**Resumen:** las 24 vistas del grupo (43.210 palabras, el 40,8 % de las 106.006 del portal) pasan a **9 vistas**:

| Capítulo de llegada | Vista nueva | Reúne |
|---|---|---|
| El PLADECO | `#cronograma-gantt` · Cómo se hizo el plan | cronograma-gantt, comisiones, equipo |
| El PLADECO | `#historia` · Historia de Rengo | historia |
| Cómo se cumple | `#recursos` · Con qué recursos cuenta Rengo y cómo se paga el plan | situacion-financiera, cuenta-publica, financiamiento, inversion-subdere, inversion-bip-sni |
| Cómo se cumple | `#red-actores` · Quién trabaja con quién | sna-gobernanza, sna |
| Concejo Municipal | `#concejo` · Qué debe revisar quien vota | validacion-concejo, faq-concejo, compromisos, hoja de ruta (de cronograma-gantt), protocolo de actualización (de institucional) |
| Consulta y descargas | `#preguntas` · Preguntas frecuentes y glosario | faq, glosario |
| Consulta y descargas | `#descargas` · Documentos y datos abiertos | documentos, datos-abiertos |
| Consulta y descargas | `#anexos` · Anexos técnicos | metodologia, poa, tabla de datos pendientes |
| Consulta y descargas | `#acerca` · Acerca del portal | institucional, educacion, visitas, portal-cta |

Palabras visibles: de 43.210 a unas **5.500 al abrir cada vista** (pestaña inicial, sin «Ver detalle») y unas
**13.300 si se abren todas las pestañas** sin desplegar detalles. Nada se borra: el resto pasa a pestañas, a «Ver
detalle» o a los anexos.

---

## 1. Qué hay hoy

### Dinero (5 vistas, capítulos II y VII)

**`situacion-financiera`** · Situación financiera municipal (cap. II, 4.265 palabras, 4 gráficos, 4 tablas).
Pregunta: ¿qué tan sano está el municipio? Público técnico y Concejo. Bloques: tesis, 6 KPI (autonomía 92,8 %,
razón corriente 6,42x, dependencia de transferencias 75,2 %, gasto en personal 74,0 %, ejecución de inversiones
32,2 %, ingresos propios 9 %), barra de estructura (propios 9 % · FCM 16 % · transferencias 75 %), contexto comunal,
tablas de balance e indicadores 2018/2021/2023/2024, composición del gasto, 6 hallazgos, alerta de déficit
2027-2028, trayectoria con 2 escenarios, riesgo del FCM por la «ley miscelánea» (5 escenarios, gráfico), benchmarking
SINIM 2020-2024 (gráficos y tabla), respaldo de cuentas públicas 2012-2015, recomendaciones R1-R8 y referencias.
Se repite: el respaldo de cuentas públicas se cruza con `cuenta-publica`; la brecha de captación externa y el
«financiamiento externo» con `financiamiento`; la recomendación R5 (formulación BIP/FNDR) con la Oficina de Gestión
de Proyectos de `financiamiento`.

**`cuenta-publica`** · Una década de rendición 2013-2025 (cap. II, 878 palabras, 5 gráficos). Pregunta: ¿qué rindió
el municipio cada año? Público vecino y Concejo. Bloques: marco legal (Art. 67, Ley 18.695), 4 KPI (12 cuentas;
patrimonio «−$1.460M → +$9.400M»; transparencia 97,89 %; «+900 %» inversión SECPLA), nota metodológica (años
interpolados, por validar), línea de tiempo, 5 gráficos (finanzas, transparencia, educación, salud, inversión
SECPLA), «lazo Plan ↔ Cuenta» y repositorio de 13 años con peso en MB. Se repite: patrimonio y resultado con la
tabla de balance de `situacion-financiera` (con cifras distintas, ver §4).

**`financiamiento`** · ¿De dónde salen los recursos? (cap. VII, 719 palabras, 3 gráficos + treemap + Sankey).
Pregunta: ¿cómo se pagan las 225 acciones? Público vecino y Concejo. Bloques: mix «Municipal ~64 % · FNDR ~18 % ·
Sectorial ~12 % · Otras ~6 %», brecha de captación (Rengo 6,28 % frente a 13,89 % regional, ≈$1.200M al año),
tarjetas por fuente (144 / 80 / 1 acciones), barras por eje, dona plazo × fuente, treemap del «presupuesto
estimado» por eje, Sankey fuente → eje y lectura. Se repite: el mismo mix en `faq` («¿Cómo se financian las 225
acciones?»), en el divisor del capítulo VII y en el asistente; la brecha de 6,28 % en el riesgo 2 de `compromisos`;
los ≈$1.200M en la pregunta P02 de `faq-concejo`.

**`inversion-subdere`** · Proyectos SUBDERE (cap. VII, 3.826 palabras, 5 gráficos, tabla filtrable, descargas).
Pregunta: ¿qué proyectos ha postulado y cerrado el municipio? Público técnico. Datos reales de `subdere-data.js`
(110 proyectos, $12.665,3 MM, 84 cerrados, 8 de 2025 en adelante, al 12/13-06-2026). Bloques: fecha, 4 KPI,
lectura, embudo de estados, 5 gráficos, análisis general, 7 líneas de inversión, tabla de 110 filas y aviso de
georreferenciación. Ya tiene capas de detalle (`.is-lineas`, `.is-toolbar`, `.is-wrap`). Se repite: estructura
calcada en `inversion-bip-sni`.

**`inversion-bip-sni`** · Proyectos del BIP (cap. VII, 654 palabras, 4 gráficos, tabla). Misma pregunta, cartera del
Sistema Nacional de Inversiones. **Sus 10 proyectos son ejemplos ilustrativos** («(Ej.)», códigos `30XXXXX1`,
`_prov:true`), pero los KPI muestran «Monto total (provisional)». Se repite: es el espejo de `inversion-subdere`.

### Gestión y gobernanza (6 vistas, capítulos VI y VII)

**`poa`** · Plan Operativo Anual (cap. VII, 9.218 palabras, 1 tabla, 3 controles). Pregunta: ¿quién hace cada acción
y cuándo? Público técnico (SECPLAC, direcciones). Bloques: aviso de seguimiento provisional, 4 KPI, filtros,
contador y tabla de las 225 acciones (ya marcada `.poa-table-wrap` como detalle; ~940 palabras visibles sin ella).
Estado y avance: todas «no iniciada / 0 %» (`POA_ESTADO` vacío). Se repite: la tabla reproduce responsable, plazo y
financiamiento de la Matriz (`#matriz`) y enlaza al `#semaforo`.

**`compromisos`** · Compromisos públicos (cap. VII, 2.116 palabras, 1 tabla). Pregunta: ¿qué se comprometió y qué
consta? Público Concejo y vecino. Bloques: cómo leer, resumen calculado, filtros, 10 compromisos contrastados con la
Matriz y el POA, lectura, 7 riesgos con mitigación y la «Matriz de riesgo ampliada» de 12 riesgos (`#matriz-riesgos`).
Se repite: depende de `poa` (`window.accionesPOA`); los riesgos se citan en `faq-concejo` P12 con otros nombres.

**`sna`** · ¿Quién trabaja con quién en Rengo? (cap. VI, 548 palabras, 6 gráficos). Red de 14 direcciones según las
acciones que comparten. Bloques: 4 KPI (14 actores, 127 vínculos, 6 cruces de OE, madurez «Nivel 2»), tarjetas de
actores, co-responsabilidad, centralidad, convergencia, madurez, cruces entre OE, ERD → ejes, red de OE.

**`sna-gobernanza`** · Red de gobernanza del PLADECO (cap. VII, 600 palabras, grafo D3). Red de 41 actores (15
municipales, 13 de sociedad civil, 10 supracomunales, 3 de participación formal), filtros, grafo, leyenda y 4
pestañas por público (Alcalde/Concejo, Ciudadanía, Equipo técnico, Investigación). Se repite con `sna`: mismo
método (ARS), mismos actores municipales con otro nombre (SECPLAN/SECPLAC) y otra escala. No son idénticas: `sna`
mide co-responsabilidad entre direcciones en las acciones; `sna-gobernanza` mide la red completa del proceso.

**`equipo`** · Equipo técnico (cap. VI, 279 palabras). 4 personas y grilla de direcciones. Se repite casi íntegra
en la pestaña «Quiénes somos» de `institucional` (mismas 4 personas, con correo).

**`comisiones`** · Comisiones de trabajo (cap. VI, 321 palabras). 15 sesiones por eje, 14-27 de mayo de 2026 y
«Posteriores». Se relaciona con la actividad 7.2 de la Carta Gantt («Comisiones de trabajo Concejo Municipal»).

### Concejo (2 vistas, capítulo VII)

**`validacion-concejo`** · Hoja de validación (946 palabras). Para los 6 concejales: quién aprueba qué, checklist de
10 puntos con enlaces, 3 tipos de voto con plantilla, lo que no se vota, sentido político y base legal. Tiene hoja de
estilos de impresión propia (líneas 3202-3209).

**`faq-concejo`** · Preguntas del Concejo + banco de objeciones (1.267 palabras). 12 preguntas (P01-P12) y 8
objeciones «Si te dicen X, responde Y». Declara como público al «equipo SECPLAC, el Alcalde y los concejales aliados».
Se repite con `faq` (P05 ≈ «¿Qué pasa si cambia la administración?»; P06 ≈ «¿Cómo se mide el avance?») y con
`compromisos` (P12).

### Consulta (11 vistas, capítulos I, VIII y XI)

**`faq`** · Preguntas frecuentes (326 palabras). 8 preguntas para vecinos en acordeón; alimenta además
`faqPlan` → `CHATBOT_QA` del asistente (línea 41908).

**`metodologia`** · Apéndice metodológico (7.570 palabras). 8 fichas de instrumentos (ICT, ICP, índices
institucionales, ARS/SNA, RSA, método cualitativo, registro CGR, cuenta pública), referencias APA y, al final, la
tabla **«Datos pendientes de validación institucional»** que dibuja `window.discrepanciasDatos` (6.285 palabras,
ya marcada `.dpv-wrap`). Cada fila tiene `id="dpv-<id>"` y otras vistas enlazan a ellas.

**`glosario`** · 70 términos con búsqueda y filtros (2.155 palabras). Lo usan los tooltips de siglas y 3 llamadas
`go('glosario')`.

**`documentos`** · 40 fichas (39 archivos: 35 PDF y 4 XLSX; el documento final tiene ficha sin archivo).

**`datos-abiertos`** · Catálogo generado desde `datasets.json` (2 conjuntos: MBHT y proyección demográfica), con
JSON-LD `DataCatalog`. Se repite con la pestaña «Datos Abiertos» de `institucional`, que lista 8 conjuntos distintos.

**`institucional`** · Acerca del portal (884 palabras). Pestañas Quiénes somos, Privacidad, Licencia, Datos
abiertos y Calidad; luego «Cómo se construyó este PLADECO» (4 fases, 12 fuentes) y «Protocolo de actualización del
PLADECO». Se repite con `equipo`, `datos-abiertos` y, en el método, con `metodologia`.

**`educacion`** · Aprende sobre tu comuna (106 palabras). Quiz, tour guiado y recursos para docentes.

**`visitas`** · Pulso del portal (257 palabras). Contadores y gráfico diario desde el backend de Apps Script.

**`portal-cta`** · Cierre del recorrido (121 palabras). Resumen y botones volver, buscar, copiar enlace, asistente.

**`historia`** · Historia de Rengo (cap. I, 1.675 palabras). 5 hitos, marco conceptual, por qué importa,
bibliografía. Incluye «Un proceso participativo más diverso que el de 2019», que se cruza con
`comparador-instrumentos` (grupo E).

**`cronograma-gantt`** · Cronograma (cap. I, 1.803 palabras). Carta Gantt (8 macroprocesos, 33 actividades,
54 semanas), PDF, 3 tarjetas y la «Hoja de ruta institucional» de 6 pasos (aprobación, decreto, plan anual,
tablero, encuesta, participación) con estado por `data-hito`. La hoja de ruta es lo que el Concejo necesita:
`validacion-concejo` la enlaza 3 veces como «Próximos pasos».

---

## 2. Propuesta

### 2.0 Pieza común: pestañas con dirección propia

Todas las fusiones usan el mismo mecanismo, que ya existe a medias:

- Cada vista nueva es una `<section>` hija de `#main-content`; **las secciones antiguas quedan anidadas dentro como
  paneles y conservan su `id`**. Así siguen funcionando sin tocarlas el CSS acotado (`#situacion-financiera .fin-…`,
  `#cuenta-publica .cp-…`, `#compromisos .cmp-…`, `#inversion-bip-sni …`), los `getElementById` de los renders, la
  impresión del Concejo (`#validacion-concejo`, `#faq-concejo`) y `initXTabs`, que busca `closest('section')`.
- La pestaña activa se expresa con el subestado que el motor ya entiende (`#vista/pestaña`, `window.__pvSub[vista]`
  con `aplicar()` y `estado()`, líneas 40312-40384).
- Falta un ayudante: cuando `go()` resuelve un `id` que está dentro de un panel oculto o de un bloque plegado
  (`data-capa="detalle"`), abrir ese panel o bloque antes de desplazar. Con eso funcionan solos `#poa`,
  `#matriz-riesgos`, `#dpv-<id>`, `#isTabla` y cualquier enlace antiguo.

### 2.1 `#recursos` · Con qué recursos cuenta Rengo y cómo se paga el plan

Capítulo «Cómo se cumple», con una tarjeta de acceso desde «Rengo en datos» (que apunta a `#recursos/municipio`).
Pregunta: ¿cuánta plata tiene el municipio, de dónde viene y con qué se financia el plan?

Se aparta de §5 (que dejaba finanzas en «Rengo en datos» y financiamiento en «Cómo se cumple») porque las cinco
vistas usan **bases de medición distintas** que hoy el lector no puede distinguir (ver §4). Juntas, con una sola
explicación de las bases, se lee mejor que repartidas.

Orden de bloques:

1. **Esta sección en breve** (molde) + **«Cuatro formas de medir el dinero»**: una tabla corta, sin cifras nuevas,
   que rotula la base de cada cifra: estados financieros consolidados (MM$59.733 de ingresos 2024, incluye salud y
   educación), presupuesto municipal SINIM (MM$17.779 de ingreso 2024), cartera SUBDERE (110 proyectos, $12.665,3 MM,
   suma de varios años) y mix del plan (conteo de acciones: 144 / 80 / 1). Amplía la nota «Coherencia de cifras»
   que ya existe en el bloque del FCM.
2. Pestañas:
   - **Finanzas del municipio** (`#recursos/municipio`, panel `#situacion-financiera`). Visible: tesis, 6 KPI,
     barra de estructura, 6 hallazgos y alerta. Ver detalle: contexto comunal, tablas de balance e indicadores,
     composición del gasto, trayectoria y escenarios, riesgo del FCM, benchmarking SINIM, respaldo 2012-2015,
     recomendaciones R1-R8 y referencias.
   - **Cuenta pública** (`#recursos/cuenta-publica`, panel `#cuenta-publica`). Visible: 4 KPI, nota metodológica
     (se queda a la vista porque advierte que hay años interpolados), línea de tiempo y gráfico de finanzas. Ver
     detalle: marco legal, otros 4 gráficos, lazo Plan ↔ Cuenta y repositorio.
   - **Financiamiento del plan** (`#recursos/plan`, panel `#financiamiento`). Visible: mix, brecha de captación y
     lectura. Ver detalle: tarjetas por fuente, barras por eje, dona, treemap y Sankey.
   - **Proyectos en cartera** (`#recursos/proyectos`). Visible: cartera SUBDERE (fecha, KPI, lectura, embudo,
     análisis general). Ver detalle: 5 gráficos, líneas de inversión, filtros y tabla (lo ya marcado). Debajo, la
     cartera BIP como bloque plegado, con su aviso «Datos provisionales (ejemplos)» en el título del bloque y **sin
     KPI de monto a la vista** hasta que SECPLAC cargue datos reales (decisión del municipio, §4).
3. Fuente (molde): las fuentes de cada panel se mantienen en su panel.

Palabras visibles: antes 10.342 (5 vistas). Después ~1.100 al abrir (bloque común + pestaña 1) y ~2.700 con las
cuatro pestañas.

### 2.2 `#red-actores` · Quién trabaja con quién

Capítulo «Cómo se cumple». Pregunta: ¿quiénes sostienen el plan y dónde está la red frágil?

- Pestaña **Red de gobernanza** (`#red-actores/gobernanza`, panel `#sna-gobernanza`, inicial): KPI, filtros, grafo
  D3 y leyenda. Las 4 pestañas por público pasan a bloques: «Para el Concejo y el alcalde» visible (3 hallazgos +
  5 recomendaciones); «Ciudadanía» y «Equipo técnico» en Ver detalle; «Investigación» (nota metodológica, sesgos,
  referencias) en Ver detalle con enlace a la ficha ARS/SNA de `#anexos/metodologia`.
- Pestaña **Co-responsabilidad municipal** (`#red-actores/municipal`, panel `#sna`): KPI y tarjetas de actores
  visibles; los 6 gráficos y los cruces entre OE en Ver detalle.
- Un rótulo arriba de las pestañas aclara que son dos redes distintas (41 actores del proceso / 14 direcciones según
  las acciones), para que no se lean como cifras en conflicto.

Palabras visibles: antes 1.148. Después ~400 al abrir, ~700 con ambas pestañas.

### 2.3 `#concejo` · Qué debe revisar quien vota

Capítulo propio «Concejo Municipal» (punto 1 del encargo). Pregunta: ¿qué revisa, qué pregunta y qué exige un
concejal antes y después de votar?

1. **Estado del trámite** (arriba, siempre visible): lee `versionInfo.estadoInstrumento` y el hito
   `aprobacion-concejo` («sin constancia de aprobación registrada»), sin texto nuevo.
2. Pestañas:
   - **Validación** (`#concejo/validacion`, panel `#validacion-concejo`, inicial). Visible: quién aprueba qué y
     checklist de 10 puntos. Ver detalle: tipos de voto con plantillas, lo que no se vota, sentido político, base
     legal.
   - **Preguntas** (`#concejo/preguntas`, panel `#faq-concejo`). Visible: las 12 preguntas como acordeón cerrado.
     Ver detalle: banco de 8 objeciones (decisión del municipio sobre su publicación, §4).
   - **Compromisos y riesgos** (`#concejo/compromisos`, panel `#compromisos`). Visible: cómo leer, resumen y lista
     contrastada; 7 riesgos solo con título y mitigación. Ver detalle: lectura, matriz de 12 riesgos
     (`#matriz-riesgos`).
   - **Después de aprobar** (`#concejo/despues`). Recibe la «Hoja de ruta institucional» que hoy está en
     `cronograma-gantt` (nuevo id `#hoja-ruta`, conserva sus `data-hito`) y el «Protocolo de actualización del
     PLADECO» de `institucional` (nuevo id `#protocolo-actualizacion`).
3. Botón **«Imprimir para la sesión»** que reúne las cuatro pestañas con la hoja de impresión que ya existe.

En el capítulo «Cómo se cumple» queda una tarjeta «Compromisos públicos → #concejo/compromisos», porque los
vecinos también los buscan ahí.

Palabras visibles: antes 4.329 (validación 946 + preguntas 1.267 + compromisos 2.116) más la hoja de ruta (~400) y
el protocolo (~370) que llegan. Después ~700 al abrir y ~1.900 con las cuatro pestañas.

### 2.4 `#cronograma-gantt` · Cómo se hizo el plan

Capítulo «El PLADECO». Se mantiene el id (es la vista más enlazada del grupo: 10 enlaces). Pregunta: ¿cuándo y con
quién se hizo el plan?

- Pestaña **Calendario** (inicial): bajada, KPI (8 · 33 · 54 · período · modalidad), PDF y Gantt. Ver detalle:
  lista de actividades (`cgList`) y las 3 tarjetas (modalidad, evidencia, gobernanza).
- Pestaña **Comisiones por eje** (`#cronograma-gantt/comisiones`, panel `#comisiones`).
- Pestaña **Equipo** (`#cronograma-gantt/equipo`, panel `#equipo`). «Quiénes somos» de `institucional` deja de
  repetir las tarjetas y enlaza aquí (los correos que solo están en `institucional` se suman a estas tarjetas).
- Donde estaba la hoja de ruta queda una línea: «Qué pasa después de entregar el plan → #concejo/despues».

Palabras visibles: antes 2.403 (1.803 + 321 + 279). Después ~600 al abrir, ~1.000 con las tres pestañas.

### 2.5 `#historia` · Historia de Rengo

Se queda como vista. Visible: introducción, los 5 hitos con su título y primer párrafo, «Por qué esto importa para el
PLADECO». Ver detalle: el desarrollo de cada hito, marco conceptual y bibliografía. El párrafo sobre el proceso
participativo de 2019 se coordina con el grupo E (`comparador-instrumentos`). Antes 1.675, después ~650.

### 2.6 Consulta y descargas (4 vistas fuera del recorrido principal)

Punto 5 del encargo: POA y metodología salen del recorrido y quedan **como anexos**, con una tarjeta-resumen en el
lugar del recorrido donde hoy se leen.

**`#anexos` · Anexos técnicos.** Pregunta: ¿dónde está el detalle para auditar?
- **Metodología** (`#anexos/metodologia`, panel `#metodologia`, inicial): leyenda, 8 fichas y referencias (~640
  palabras).
- **Plan Operativo Anual** (`#anexos/poa`, panel `#poa`): aviso provisional, 4 KPI, filtros y contador visibles;
  la tabla de 225 filas aparece al filtrar o con «Ver las 225 acciones» (~940 visibles).
- **Datos pendientes de validación** (`#anexos/pendientes`): la tabla `.dpv-wrap` sale de metodología a su propia
  pestaña, encabezada por un conteo por estado (calculado de `discrepanciasDatos`); filas plegadas por tema.
  Los `#dpv-<id>` siguen funcionando con el ayudante de §2.0.
- En el recorrido: el grupo A (`semaforo`/`gestion`) recibe una tarjeta con los 4 KPI del POA que enlaza a
  `#anexos/poa`; la Matriz enlaza igual.

Antes 16.788 (7.570 + 9.218). Después ~640 al abrir, ~1.730 con las tres pestañas sin desplegar tablas.

**`#preguntas` · Preguntas frecuentes y glosario.** Pestañas **Para vecinos y vecinas** (`#preguntas/vecinos`,
panel `#faq`) y **Glosario** (`#preguntas/glosario`, panel `#glosario`). Al final de la primera: «¿Eres concejal o
concejala? → #concejo/preguntas». Antes 2.481. Después ~350 al abrir, ~2.500 con el glosario (es una herramienta
de búsqueda: se mantiene completo).

**`#descargas` · Documentos y datos abiertos.** Pestañas **Documentos** (`#descargas/documentos`, panel
`#documentos`: 40 fichas, visibles nombre, formato y peso; descripción en Ver detalle) y **Datos abiertos**
(`#descargas/datos`, panel `#datos-abiertos`: catálogo de `datasets.json`). La lista de 8 conjuntos de
`institucional` se mueve aquí en Ver detalle, tal como está, a la espera de la decisión de §4. Antes 2.676.
Después ~700 al abrir, ~1.300 con ambas.

**`#acerca` · Acerca del portal.** Pestañas **El portal** (`#acerca/portal`, panel `#institucional`: privacidad,
licencia, calidad y «Cómo se construyó»), **Aprende** (`#acerca/aprende`, panel `#educacion`) y **Pulso del
portal** (`#acerca/pulso`, panel `#visitas`). `portal-cta` deja de ser vista: pasa a bloque de cierre global
(`data-pv-global`) al pie de la última vista de cada capítulo, o al final de `#acerca` si se prefiere no
repetirlo. Antes 1.368. Después ~400 al abrir, ~800 con las tres.

### 2.7 Cuadro de palabras

| Vista nueva | Antes | Al abrir | Todas las pestañas |
|---|---:|---:|---:|
| `#recursos` | 10.342 | ~1.100 | ~2.700 |
| `#red-actores` | 1.148 | ~400 | ~700 |
| `#concejo` | 4.329 (+ ~770 que llegan) | ~700 | ~1.900 |
| `#cronograma-gantt` | 2.403 | ~600 | ~1.000 |
| `#historia` | 1.675 | ~650 | ~650 |
| `#anexos` | 16.788 | ~640 | ~1.730 |
| `#preguntas` | 2.481 | ~350 | ~2.500 |
| `#descargas` | 2.676 | ~700 | ~1.300 |
| `#acerca` | 1.368 | ~400 | ~800 |
| **Total** | **43.210** | **~5.540** | **~13.280** |

---

## 3. Tabla de redirecciones

Con la pieza de §2.0 los ids antiguos siguen existiendo (paneles anidados), así que no hace falta un mapa de alias:
el motor encuentra el id, muestra la vista y el ayudante abre la pestaña. La columna derecha es la dirección
canónica que deben usar los enlaces nuevos.

| `#id` antiguo | `#id` nuevo (pestaña o bloque) |
|---|---|
| `#situacion-financiera` | `#recursos/municipio` |
| `#cuenta-publica` | `#recursos/cuenta-publica` |
| `#financiamiento` | `#recursos/plan` |
| `#inversion-subdere` | `#recursos/proyectos` (bloque SUBDERE) |
| `#inversion-bip-sni` | `#recursos/proyectos` (bloque BIP, plegado) |
| `#sna-gobernanza` | `#red-actores/gobernanza` |
| `#sna` | `#red-actores/municipal` |
| `#validacion-concejo` | `#concejo/validacion` |
| `#faq-concejo` | `#concejo/preguntas` |
| `#compromisos` | `#concejo/compromisos` |
| `#matriz-riesgos` | `#concejo/compromisos` (bloque Ver detalle) |
| hoja de ruta (hoy sin id, dentro de `#cronograma-gantt`) | `#concejo/despues` → `#hoja-ruta` |
| protocolo (hoy sin id, dentro de `#institucional`) | `#concejo/despues` → `#protocolo-actualizacion` |
| `#cronograma-gantt` | `#cronograma-gantt` (pestaña Calendario) |
| `#comisiones` | `#cronograma-gantt/comisiones` |
| `#equipo` | `#cronograma-gantt/equipo` |
| `#historia` | `#historia` (sin cambio) |
| `#metodologia` | `#anexos/metodologia` |
| `#poa` | `#anexos/poa` |
| `#dpv-<id>` (filas de discrepancias) | `#anexos/pendientes` (fila `#dpv-<id>`) |
| `#faq` | `#preguntas/vecinos` |
| `#glosario` | `#preguntas/glosario` |
| `#documentos` | `#descargas/documentos` |
| `#datos-abiertos` | `#descargas/datos` |
| `#institucional` | `#acerca/portal` |
| `#educacion` | `#acerca/aprende` |
| `#visitas` | `#acerca/pulso` |
| `#portal-cta` | bloque de cierre global (o `#acerca`, al final) |

Referencias a revisar al implementar (no son `href`): `sitemap.xml` (financiamiento, compromisos,
validacion-concejo, faq-concejo, faq ×2, glosario, documentos, educacion, institucional, historia,
cronograma-gantt); URL del JSON-LD `DataCatalog` (`…#datos-abiertos`); `ancla:` de `faqPlan` del asistente (equipo,
financiamiento, cronograma-gantt…); `lazo[].go` de `window.cuentasPublicas` (situacion-financiera, financiamiento);
`go` de las fichas de `apendiceMetodologico`; `sectionNames` de la analítica (línea 28798); índice del Resumen
(línea ~17785); `TOUR_STEPS` (último paso apunta a `#institucional`); los 3 enlaces «Revisar Próximos pasos» de
`validacion-concejo`, que hoy van a `#cronograma-gantt` y deben ir a `#concejo/despues`.

---

## 4. Riesgos y dudas

### 4.1 Montos repetidos entre las cinco vistas de dinero: no coinciden

Ninguna de estas diferencias se resuelve aquí. Las marcadas «nueva» no están en `window.discrepanciasDatos` y
conviene agregarlas (o ampliar la fila indicada).

1. **Patrimonio (nueva, ampliar `patrimonio-municipal`).** `#situacion-financiera` (EEFF, MM$): 2018 15.742 ·
   2021 23.777 · 2023 31.406 · 2024 33.827. `#cuenta-publica` (serie `patrimonio`, millones): 2018 3.500 ·
   2021 8.100 · 2023 9.400, y KPI «−$1.460M → +$9.400M». La fila existente compara `#foda`, `#viz` y
   `#cuenta-publica`, pero no los estados financieros, que dan valores entre 3 y 4 veces mayores para los mismos años.
2. **Resultado del ejercicio / superávit (nueva).** `#situacion-financiera`: 2018 1.307 · 2021 3.683 · 2023 3.184.
   `#cuenta-publica` (serie `superavit`): 2018 820 · 2021 2.085 · 2023 1.500.
3. **Años de los puntos-ancla de la cuenta pública (nueva, ampliar `cplt-9789-anio`).** La nota y `anclas` de
   `#cuenta-publica` dicen matrícula 9.844 y CPLT 90,73 % en **2018**; en la serie (`anos` 2012-2023) ambos valores
   están en la posición de **2019**. La transparencia 97,89 % se ancla en la cuenta **2025**, pero la serie la pone
   en **2023**.
4. **Dependencia del FCM (nueva).** Todo en `#situacion-financiera`: barra de estructura «FCM 16 %» (EEFF);
   bloque de riesgo «55,8 % del ingreso municipal» (SINIM 2024); contexto «60,7 % de dependencia del FCM» (SINIM
   2022); benchmarking «subió de 51 % a 55 %» (2020-2024) y fila «Dependencia FCM / ingresos propios 61». La nota
   «Coherencia de cifras» explica 55,8 % frente a 75,2 %, pero no el 16 % ni el 60,7 %: si 60,7 % fuera FCM sobre
   ingreso en 2022, contradice que la dependencia «subió» hasta 55 % en 2024; podría ser FCM sobre ingresos propios
   (como el 61), y el portal no lo dice.
5. **Tasas de ejecución (nueva).** `#situacion-financiera` KPI: «Ejecución de inversiones 32,2 %» (2024; 76 % en
   2018, EEFF). `#situacion-financiera` benchmarking: «72 % de ejecución presupuestaria 2024» (86 % en 2020, SINIM).
   `#compromisos` riesgo 5: «la tasa es 30,7 % (cayó desde 49,4 %)», sin fuente ni definición.
6. **Gasto en personal (nueva).** `#situacion-financiera` KPI y gasto: 74,0 % del gasto total, MM$46.235 (EEFF
   2024). Benchmarking: «Personal / gasto corriente 46 %» (SINIM). Riesgo FCM: la pérdida de MM$1.191 equivale al
   «17,3 % del gasto anual en personal», lo que supone una base muy inferior a los MM$46.235. Son bases distintas
   (consolidado frente a municipal) y solo la primera se rotula.
7. **Inversión municipal por año (nueva).** `#situacion-financiera` riesgo FCM: MM$1.191 «equivale a un año completo
   de la inversión municipal de Rengo». `#situacion-financiera` hallazgos: «~MM$3.526/año sin ejecutar».
   `#cuenta-publica` serie «Inversión SECPLA»: 18.211 (2018) y 20.000 (2023) millones; KPI «+900 %».
   `#inversion-subdere`: suma de proyectos con año 2023 en `subdere-data.js`, $957,7 millones. `#financiamiento`:
   brecha de captación ≈$1.200M al año. Miden universos distintos (cartera, ejecución, presupuesto, fondos
   concursables) y ninguna vista lo explica.
8. **Mix de financiamiento dentro de `#financiamiento` (nueva).** Tarjetas: «Municipal ~64 % · FNDR ~18 % ·
   Sectorial ~12 % · Otras ~6 %» (repetido en `#faq`, en el divisor del capítulo VII y en el asistente). Tarjetas
   por fuente (`renderFinCards`, `FINANC_ACC`), dona y Sankey: Municipal 144 (64,0 %), FNDR 80 (35,6 %),
   Sectorial 1 (0,4 %) acciones, y ninguna «Otras». Solo coincide el 64 %. Además, el «Hallazgo clave» presenta
   144 acciones de responsabilidad municipal como si fueran el 64 % del financiamiento.
9. **Distribución por eje dentro de `#financiamiento` (nueva).** Barras `renderFinEje`: Municipal
   [40, 16, 12, 15, 18, 43], FNDR [18, 2, 2, 38, 13, 7]. Sankey `renderSankeyFlow`: Municipal [35, 12, 10, 28, 20, 39],
   FNDR [22, 6, 4, 24, 12, 12]. Los totales del Sankey dan Urbano 52 y Gestión 51 frente a 53 y 50 de la matriz
   (fila `acciones-200-225`: 58 + 18 + 14 + 53 + 32 + 50).
10. **Treemap sin fuente (nueva).** `#financiamiento`: «presupuesto estimado (MM$)» por eje, 4.200 + 3.100 + 2.800 +
    7.500 + 2.900 + 2.000 = 22.500, sin fuente propia ni otra vista que lo respalde.
11. **Período de la cartera SUBDERE (nueva).** Fuente de `#inversion-subdere`: «datos desde 2014». `subdere-data.js`
    trae proyectos desde 2006 (1 en 2006, 2 en 2009, 8 en 2010, 12 en 2011…). La lectura habla del «ciclo de
    evaluación del SNI» para proyectos SUBDERE (PMU, PMB…), que no pasan por el SNI.
12. **Cartera BIP ilustrativa (decisión del municipio).** `#inversion-bip-sni` muestra 10 proyectos de ejemplo que
    suman $29.680 MM como KPI «Monto total (provisional)», al lado de la cartera SUBDERE real ($12.665,3 MM). Un
    lector puede compararlos. `#institucional` cita además «BIP: cartera de proyectos 2014-2025» entre sus fuentes.
    Propuesta: plegarla y sin KPI de monto a la vista; retirarla o mantenerla lo decide SECPLAC.

### 4.2 Otras cifras que no coinciden entre vistas del grupo

13. **Redes de actores (nueva).** `#sna`: 14 actores, 127 vínculos. `#sna-gobernanza`: 41 actores (15 municipales),
    74 vínculos en `GOB_SNA.edges`, 6 comunidades. Dentro de `#sna`: el par DOM–SECPLAC comparte 41 acciones
    (`SNA_PAIRS`) pero SECPLAC tiene 28 (`SNA_ACTORS`); las acciones de los 14 actores suman 170, no 225.
    `#sna-gobernanza` usa «SECPLAN»; el resto del portal, «SECPLAC». `#sna` habla de «32 Objetivos Estratégicos»
    sin decir cuál de los dos conjuntos (fila `objetivos-32-27`).
14. **Organizaciones (nueva, ampliar `participacion-totales`).** 89: `#sna-gobernanza` (pestaña Ciudadanía y
    fuente). 95: `#faq`, `#portal-cta`, `#institucional` («472 vecinos de 95 organizaciones» y conjunto «95
    Organizaciones Sociedad Civil»). La fila existente solo registra 89.
15. **Riesgos (nueva).** `#compromisos`: 7 riesgos (político, financiero, equipo, liderazgo, ejecución, oportunidad,
    legitimidad) y una matriz de 12 (R1-R12). `#faq-concejo` P12: «7 riesgos en #compromisos: cambio de gobierno,
    captación insuficiente, resistencia interna, baja participación ciudadana, dependencia de funcionarios clave,
    vacío normativo nacional y crisis presupuestaria». No corresponden uno a uno; «vacío normativo nacional» no
    aparece en `#compromisos`.
16. **Plan anterior dentro de `#faq-concejo` (ampliar `cumplimiento-plan-anterior`).** P08: «PLADECO 2019-2031».
    P10: «PLADECO 2015-2024».
17. **Tour guiado (nueva).** `#educacion`: «Tour Guiado de 8 pasos». `TOUR_STEPS`: 7 pasos.
18. **Datos abiertos (nueva).** `#datos-abiertos` (`datasets.json`): 2 conjuntos. Pestaña «Datos Abiertos» de
    `#institucional`: 8 conjuntos con formato y tamaño (p. ej. «Matriz 225 Acciones · XLSX · 2.1 MB», «21 Unidades
    Vecinales · GEOJSON · 320 KB»), cuyos botones llevan a secciones y no a archivos. Un comentario de v45.356 en
    `#faq` constata que ninguna ficha de `#documentos` ofrece XLSX de la matriz ni GeoJSON (la matriz se descarga
    en CSV desde `#matriz`).
19. **ERD (nueva).** «ERD O'Higgins 2030» en `#institucional` (12 fuentes); «ERD O'Higgins 2024-2036» en
    `#faq-concejo` P10 y en la fuente de `#sna`.
20. **Comisiones.** El filtro «15 Mayo» de `#comisiones` no tiene sesiones (los datos dicen «17 Mayo»), así que las
    dos sesiones del 17 solo aparecen en «Todas». Es un error de filtro, no de dato. Duda para SECPLAC: ¿las
    comisiones del 14 al 27 de mayo son las «Comisiones de trabajo Concejo Municipal» de la actividad 7.2 de la
    Gantt (semana 4 de mayo a semana 2 de junio)?
21. Ya registradas y que reaparecen en el grupo: entrevistas «40», «40+», «120+» frente a 115
    (`participacion-totales`), en `#institucional`, `#metodologia`, `#validacion-concejo` y `#faq-concejo`; votación
    «jul-ago 2026» en `#validacion-concejo` frente a junio en la Gantt (`aprobacion-fecha-prevista`); «11
    direcciones» y 13 tarjetas de `#equipo` (`direcciones-municipales`); «ICT · 56 Espacios» (`ict-56-65`);
    hospital $20.000M (`compromisos-seleccion-y-cifras`).

### 4.3 Riesgos de pérdida de datos al mover HTML

- **Gráficos en pestañas ocultas.** Chart.js, el treemap (`canvas` con `getBoundingClientRect`) y el Sankey se
  dibujan con ancho 0 si su panel está oculto. Hay que dibujar al abrir la pestaña (no al cargar), igual que hace
  `POR_VISTA`, y reclavar `POR_VISTA` en la vista nueva y la pestaña.
- **Grafo D3 de gobernanza.** Se dibuja con un `IntersectionObserver` sobre `#sna-gobernanza`; dentro de una pestaña
  oculta nunca se intersecta. Debe dispararse al abrir la pestaña.
- **Selector de ancho completo** `#main-content > #inversion-subdere` deja de aplicar si la sección se anida;
  pasarlo a la vista `#recursos` o a la pestaña.
- **`initXTabs` mira `closest('section')`.** Si `educacion` e `institucional` se anidan como `<div>`, sus pestañas
  internas se pisarían entre sí. Por eso los paneles deben seguir siendo `<section>`.
- **Capas de detalle.** `CAPAS_DETALLE` está indexado por id de sección (`poa`, `metodologia`, `inversion-subdere`);
  sigue sirviendo si los ids se conservan.
- **Discrepancias.** La tabla `.dpv-wrap` se dibuja una vez y otros bloques añaden filas a `discrepanciasDatos` en
  distintos puntos del archivo (líneas 33093, 41490, 45215, 45400, 45427, 46224, 46697, 47340, 47398). Al moverla a
  su pestaña hay que conservar el momento del render para no perder filas.
- **Hoja de ruta.** Su estado lo calcula un recorrido global de `[data-hito]` (línea 46179); se puede mover sin
  cambios, pero los enlaces de `validacion-concejo` deben apuntar a su nuevo lugar.

### 4.4 Decisiones que necesitan al municipio

1. **Banco de objeciones de `faq-concejo`.** Declara como destinatarios a «el equipo SECPLAC, el Alcalde y los
   concejales aliados». En una ruta pública dirigida a todo el Concejo puede leerse como argumentario de una parte.
   ¿Se publica, se pliega (propuesta) o pasa a un documento interno?
2. **Cartera BIP de ejemplo** (punto 12): ¿se mantiene visible hasta tener datos reales?
3. **Plazos vencidos escritos en futuro en la ruta del Concejo.** `#validacion-concejo`: «votarán el PLADECO entre
   jul-ago 2026». `#compromisos`: «si esos hitos no están cumplidos en octubre de 2026» y riesgo 6 «antes de octubre
   2026». A la fecha (08-12-2026) ya pasaron y no hay constancia registrada. La hoja de ruta ya los trata con
   `data-hito`; estos textos no.
4. **Texto legal de la hoja de validación.** «Plazo legal: 60 días… Si transcurre el plazo sin pronunciamiento
   expreso, el PLADECO se entiende aprobado» (también en `faq-concejo` P03). Conviene que Secretaría Municipal o
   asesoría jurídica confirme la redacción antes de destacarla en la ruta del Concejo.
5. **Taxonomía de ejes.** `#inversion-subdere` e `#inversion-bip-sni` usan la nomenclatura del Mapa de
   articulación y `#financiamiento` la de la matriz; no se renombra nada (regla 4, filas `taxonomia-ejes` y
   `ejes-nomenclatura`).
6. **Correo de contacto.** `#institucional` usa `contacto@municipalidadrengo.cl` y las tarjetas del equipo
   `@munirengo.cl`. Confirmar cuál es el oficial.

---

## 5. Esfuerzo de implementación y funciones JS

**Prerrequisito común (medio):** componente de pestañas con `window.__pvSub[vista]`, ayudante «abrir el panel del
destino» en `go()` y en el oyente de clics del motor (líneas 40378-40407), dibujo diferido al abrir pestaña y
reclave de `POR_VISTA`. Se hace una vez y lo usan las 7 vistas con pestañas.

| Vista nueva | Esfuerzo | Funciones y datos de los que depende (no romper) |
|---|---|---|
| `#recursos` | **Alto** | `situacion-financiera`: IIFE con `window.estadosFinancieros` (dibuja `finThesis`, `finKpis`, `finFinanciamiento`, `finContexto`, `finResumen`, `finIndicadores`, `finGasto`, `finHallazgos`, `finAlerta`, `finTrayectoria`, `finRespaldo`, `finRecom`, `finReferencias`); `renderFinFCM` y el bloque de benchmarking (`window.finRiesgoFCM`, `window.finBenchmarkSINIM`, ~42855-42990, Chart.js). `cuenta-publica`: `window.cuentasPublicas`, `runCP` = `renderCPStatic` + `renderCPCharts` (`cpFinanzas`, `cpTransparencia`, `cpEducacion`, `cpSalud`, `cpInversion`), `window.renderCuentaPublica`, se ejecuta en `load`. `financiamiento`: `POR_VISTA['financiamiento']` = `renderFinCards` (`FINANC_ACC`), `renderFinEje`, `renderPlazoFin`, `renderTreemapFin`; `renderSankeyFlow` (se llama al cargar, línea 33225). `inversion-subdere`: `subdere-data.js` → `window.SUBDERE_DATA`, IIFE `render()` → `isContent`, gráficos `isChEstado`, `isChAnio`, `isChProg`, `isChTipo`, `isChEje`, `window.__subdereRender`, descargas CSV/Excel/PDF, `CAPAS_DETALLE`, selector de ancho completo. `inversion-bip-sni`: IIFE con `proyectosBIP`, gráficos `bipChEtapa`, `bipChAnio`, `bipChSector`, `bipChEje`. |
| `#red-actores` | Medio | `sna-gobernanza`: `GOB_SNA`, `GOB_COMMUNITIES`, `renderGobSNA` (D3 desde CDN, carga diferida por `IntersectionObserver`), `filterGobTipo`, `filterGobEdge`, `switchGobTab`, `clearGobEgo`, KPI `gobKpiNodos`/`gobKpiAristas`/`gobKpiDens`. `sna`: `POR_VISTA['sna']` = `renderSNAActors`, `renderCoresp`, `renderCentral`, `renderConverg`, `renderMaturity`, `renderCrossLinks`, `renderERD`, `renderOENet` (`SNA_ACTORS`, `SNA_PAIRS`). No confundir con `renderSNAGraph` (red de `sociedad-civil`, grupo D). |
| `#concejo` | Medio | `validacion-concejo` y `faq-concejo`: HTML estático + CSS de impresión (3202-3209). `compromisos`: `renderCompromisos` (`COMPROMISOS_PUBLICOS`, `_POL`, `window.accionesPOA`), `filterCompromisos`, `window.compromisosEstado`; depende de que el IIFE del POA haya corrido. Hoja de ruta: estado por `[data-hito]` (46179) y `versionInfo`/`constanciasHitos`. |
| `#cronograma-gantt` | Medio-bajo | `CG_DATA`, `cgRender`, `cgRenderList`, tooltip `cgTooltip`, filtros `cgFilterRow`, KPI derivados (28362). `comisiones`: `COMISIONES`, `renderComisiones` (init 28946), `filterCom`. `equipo`: `renderEquipo` (init 28947). |
| `#historia` | Bajo | HTML estático; lightbox del collage (`openLightbox`, `GALERIA_FOTOS`). |
| `#anexos` | Medio | `metodologia`: `renderApendice` (`window.apendiceMetodologico`, en `load`), render de `.dpv-wrap` desde `window.discrepanciasDatos` (~43575, filas `dpv-<id>`). `poa`: IIFE ~41040-41200 (`POA_ESTADO`, `_POL`, `POA_META_LINK`, `window.accionesPOA`; dibuja `poaKpis`, `poaFilters`, `poaCount`, `poaBody`); `SKIP_ID` del enlazador de siglas (41625) excluye `poaBody` y `poaFilters`. |
| `#preguntas` | Bajo | `faq`: acordeón estático; `faqPlan` → `CHATBOT_QA` (41908, usa `ancla`). `glosario`: 70 términos estáticos, IIFE de búsqueda y filtros (~20484), `window.glosario`, tooltips de siglas y `go('glosario')` ×3. |
| `#descargas` | Bajo | `documentos`: 40 fichas estáticas `.tr-card`, estado por `[data-hito]` en la ficha del documento pendiente. `datos-abiertos`: `fetch('datasets.json')` → `dsGrid`, `daFilters`; JSON-LD con la URL `#datos-abiertos`. |
| `#acerca` | Medio | `institucional`: `initXTabs` (32894, panel por `closest('section')`). `educacion`: `renderQuiz` (`quizBox`), `startTour` (`TOUR_STEPS`, último paso apunta a `#institucional`). `visitas`: `BACKEND_URL` (32046), contadores `vk*`, `visitDailyChart`. `portal-cta`: `openPortalSearch`, copiar enlace, asistente; `#btnTop` y `#searchFab` ya son globales. |

Orden sugerido: prerrequisito común → `#anexos` y `#preguntas` (bajo riesgo, prueban el mecanismo) → `#concejo` →
`#cronograma-gantt` → `#red-actores` → `#acerca` y `#descargas` → `#recursos` al final, por la cantidad de gráficos.
En cada paso, revisar 375 y 1440 px, abrir cada `#id` antiguo de la tabla de §3 y comprobar que los gráficos de la
pestaña se dibujen al abrirla.
