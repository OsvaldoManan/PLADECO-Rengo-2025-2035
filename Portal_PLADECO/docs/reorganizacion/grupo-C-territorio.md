# Grupo C · Territorio y temas sectoriales

Propuesta de reorganización (no implementada). Rama `mejora-visual`, v45.387, leída el 08-12-2026.
Vistas del grupo: `mapa`, `territorios-prioritarios`, `territorio`, `comparador-uv`, `calculadora-uv`, `cuadernillo`,
`ict-espacios-publicos`, `seguridad-vial`, `seguridad-publica`, `movilidad-vial`.

Los números de línea son de `Portal_PLADECO/index.html` en esta versión. Las palabras «antes» vienen de
`inventario-vistas.tsv`; las de «después» son estimaciones y se indican como tales. Toda cifra citada sale del código,
con la vista o la estructura de datos donde aparece.

---

## 1. Qué hay hoy

Suma del grupo según el inventario: **13.157 palabras**, 4 mapas Leaflet, 21 gráficos, 7 tablas.

| Vista (cap.) | Palabras | Gráf. | Mapas | Tablas |
|---|---|---|---|---|
| `ict-espacios-publicos` (III) | 3.004 | 5 | 1 | 2 |
| `seguridad-publica` (III) | 2.268 | 6 | 0 | 1 |
| `seguridad-vial` (III) | 1.906 | 5 | 1 | 0 |
| `movilidad-vial` (III) | 1.906 | 4 | 0 | 2 |
| `mapa` (III) | 1.171 | 0 | 1 | 0 |
| `territorios-prioritarios` (III) | 1.034 | 0 | 1 | 1 |
| `territorio` (III) | 613 | 0 | 0 | 1 |
| `calculadora-uv` (X) | 481 | 0 | 0 | 0 |
| `comparador-uv` (III) | 398 | 1 | 0 | 0 |
| `cuadernillo` (X) | 376 | 0 | 0 | 0 |

### Herramientas por unidad vecinal (cinco vistas, cuatro registros de datos)

- **`mapa` · Explora tu territorio** (l. 14393). Pregunta: «¿Qué datos hay sobre mi localidad o mi unidad vecinal?».
  Público: vecinos. Mapa `#mapContainer` con tres capas (Población, Inversión BIP, Proyectos BIP) sobre `UV_DATA`
  (25 filas). Encima, el módulo de ficha territorial (l. 44060–44540) inyecta selector `#etSel`, lista alternativa de
  los 25 territorios y una ficha `#etFicha` con población de referencia, proyectos BIP, ICP de la localidad censal y
  espacios ICT cercanos. **Repite:** población, BIP e inversión de `territorio` y `comparador-uv`; ICP y espacios ICT
  de `territorios-prioritarios` (mismo radio de asociación, lo dice el propio código en l. 44209).
- **`territorios-prioritarios` · Cruce de capas** (l. 14409). Pregunta: «¿Qué localidades necesitan prioridad?».
  Público: Concejo y técnicos. Mapa `#tpMap` con capas ICP, espacios ICT y siniestros; ranking de las 24 localidades
  de `CENSO_LOCALIDADES_GEO` por ICP, con ICT y siniestros como «contexto» por cercanía (radio 2,5 km,
  `joinRadiusKm`). **Repite:** ICP de la ficha de `mapa`; puntos ICT de `ict-espacios-publicos`; siniestros de
  `seguridad-vial` (lee el mismo `seguridad-vial.json`).
- **`territorio` · 21 Unidades Vecinales** (l. 14425). Pregunta: «¿Cómo se compara cada unidad vecinal en población e
  inversión?». Público: técnicos y Concejo. Tabla ordenable y filtrable de `UV_DATA` (25 filas: 21 UV con código + 4
  localidades sin UV, nota de escala generada en l. 43920) con población, NNA, proyectos BIP, inversión, por cápita y
  por 1.000 hab. **Repite:** los mismos campos que la ficha de `mapa` y las tarjetas de `comparador-uv`.
- **`comparador-uv`** (l. 14449). Pregunta: «¿En qué se diferencian dos unidades vecinales?». Dos selectores sobre
  `UV_DATA`, dos tarjetas (población, NNA, BIP, inversión, tipo, BIP/1.000 hab) y un radar `#chartRadarUV`.
  **Repite:** íntegramente los datos de `territorio`, de a dos filas.
- **`calculadora-uv`** (cap. X, l. 21298). Pregunta: «¿Qué acciones del plan tocan mi unidad vecinal?». Selector
  sobre **otro registro**, `CUV_UVS` (21 UV), radar antes/después de cuatro dimensiones MBHT y lista de acciones de
  `CUV_ACCIONES`; nota metodológica de tres párrafos y nota de transparencia. **Repite:** el selector de UV (con otros
  nombres) y el ICT por UV.
- **`cuadernillo`** (cap. X, l. 21121). Pregunta: «¿Cómo obtengo un resumen impreso para mi unidad vecinal?».
  Selector con 21 opciones escritas en el HTML que leen **un tercer registro**, `UV_CUADERNILLO` (l. 34181), y generan
  un PDF con jsPDF (índices SIVUST, espacios ICT, proyectos, destacado). **Repite:** los datos de la ficha, con otras
  cifras.

### Temas sectoriales

- **`ict-espacios-publicos` · Índice de Calidad Territorial** (l. 11049–11493). Pregunta: «¿En qué estado están las
  plazas, parques y espacios públicos?». Públicos mezclados: vecinos (mapa, tarjetas) y técnicos (método, glosario,
  tabla por zona). Bloques: tres párrafos de método en el encabezado, llamada al PDF del informe (~54 MB), hero con ICT
  promedio, 5 tarjetas por estado, franja de zonas, cuatro pestañas propias (Mapa `#ictMap`, Análisis con 3 gráficos,
  Priorización con matriz y 2 gráficos, Catastro con tabla/tarjetas de los 65 espacios), «6 líneas de intervención»,
  metodología, 5 agrupaciones, glosario de estados, tipologías, hallazgos, tabla comparativa por 4 zonas y lectura.
  **Repite:** los 65 puntos también salen en `territorios-prioritarios` y en la ficha de `mapa`; el método se explica
  tres veces (encabezado, hero y bloque `#ict-metodologia`).
- **`seguridad-vial`** (l. 11753). Pregunta: «¿Dónde, cuándo y por qué ocurren los siniestros?». Público: vecinos y
  Concejo. 6 KPI, 5 gráficos, mapa `#svMap` con filtro por año y mapa de calor, corredor crítico, 6 lecturas y cartera
  de proyectos en acordeón. Datos en `seguridad-vial.json` (905 registros, 903 georreferenciados). **Repite:** el
  corredor central con la recomendación 5 de `movilidad-vial` («Seguridad vial en ejes residencial–conexión»), que
  enlaza aquí; la capa de siniestros de `territorios-prioritarios`.
- **`seguridad-publica`** (l. 12017). Pregunta: «¿Qué delitos se registran en Rengo y dónde están los focos?».
  Público: Concejo y técnicos. Lectura de apertura, 6 gráficos (ranking, evolución, macrogrupos, serie de 180
  semanas, umbral z, estacionalidad), 6 lecturas, 6 nudos críticos, líneas de acción y tabla de 8 indicadores con
  línea base 2025. Fuente Ley STOP (14.765 registros). **Repite:** reutiliza las clases `.sv-*` de `seguridad-vial`;
  la cifra de VIF aparece con otros valores en `foda`, `matriz` y el asistente (ver §4).
- **`movilidad-vial`** (l. 12258). Pregunta: «¿Cómo se mueve Rengo y cuánto crece el tránsito?». Público: técnicos y
  Concejo. Idea fuerza, 6 cifras, 4 gráficos, línea temporal 2015–2035, 6 tarjetas de análisis, tabla TMDA por eje,
  6 recomendaciones en acordeón, matriz de 5 indicadores, 5 «desafíos nacionales e internacionales» y 8 referencias
  APA. Datos en `window.VIAL_DATA` (l. 12382). **Repite:** estructura idéntica a `seguridad-vial` (KPI → gráficos →
  análisis → cartera → indicadores) y el corredor central.

---

## 2. Propuesta

**De 10 vistas a 4.** Las cinco herramientas por unidad vecinal y los territorios prioritarios se reúnen en una sola
«ficha de mi barrio» con pestañas; seguridad vial y movilidad pasan a una vista de tránsito con dos pestañas;
espacios públicos y seguridad pública quedan como vistas propias, con su detalle técnico plegado.

| Vista resultante | Reúne | Palabras antes | Visibles al abrir (estimación) |
|---|---|---|---|
| 1. `mapa` · Tu barrio o localidad | mapa, territorio, comparador-uv, territorios-prioritarios, calculadora-uv, cuadernillo | 4.073 | ~1.000 |
| 2. `ict-espacios-publicos` · Espacios públicos | ict-espacios-publicos | 3.004 | ~1.100 |
| 3. `seguridad-publica` · Seguridad pública | seguridad-publica | 2.268 | ~1.000 |
| 4. `seguridad-vial` · Tránsito y movilidad | seguridad-vial, movilidad-vial | 3.812 | ~1.400 |
| **Total** | | **13.157** | **~4.500** |

«Visibles al abrir» = pestaña por defecto, sin desplegar «Ver detalle». No se borra texto con datos: lo que deja de
estar a la vista pasa a otra pestaña o a una capa `data-capa="detalle"`. El texto total baja solo por la fusión de
encabezados, «en breve» y pies de fuente repetidos (estimación: unas 300 a 400 palabras de las 13.157), y esos pies se
conservan íntegros en un bloque de fuentes único por vista.

Coordinación con el grupo B: `desigualdad`, `territorial-adv` y `mbht-bienestar` (que el §5 también pone en «Tu
territorio») son del grupo B. Esta propuesta no las toca, pero la vista 1 debería enlazarlas desde su pestaña
«Prioridades» y no repetir sus cifras.

### Vista 1 · `mapa` · «Tu barrio o localidad»

Pregunta: **¿Cómo está mi barrio o localidad y qué propone el plan para él?** Público principal: vecinos; la pestaña
«Prioridades» y la tabla sirven al Concejo.

Se usa `#mapa` como sección anfitriona porque el módulo de ficha territorial y `renderMap` ya dependen de ese id
(`getElementById('mapa')`, l. 44390) y es el destino con más entradas (3 `href`, tour guiado, asistente).

Orden de bloques:

1. Molde: «Esta sección en breve», cifra (21 UV + 4 localidades sin UV, de `MOLDE_SECCIONES.territorio`), lectura,
   implicancia, fuente.
2. Selector único «Elige tu territorio» (`#etSel` existente) + lista alternativa plegada (ya existe como `<details>`).
3. Pestañas:
   - **Mi barrio** (por defecto): mapa `#mapContainer` con sus tres capas + ficha `#etFicha`. Visible: selector, mapa,
     ficha. A «Ver detalle»: centroide, fuentes por indicador y las ausencias declaradas de la ficha.
   - **Comparar**: tabla de los 25 territorios (ex `territorio`, con su nota de escala) y, debajo, «Comparar dos»
     (ex `comparador-uv`, tarjetas + radar). Visible: tabla con filtros. A «Ver detalle»: radar (ver riesgo NNA, §4).
   - **Prioridades**: ex `territorios-prioritarios` completo (nota «Cómo leer este cruce», mapa `#tpMap`, ranking de
     24 localidades). Visible: mapa y las 6 primeras filas (`topPrioritario: 6`). A «Ver detalle»: el resto del
     ranking y la nota metodológica. Enlaces a `desigualdad`, `territorial-adv` y `mbht-bienestar`.
   - **Con el plan**: ex `calculadora-uv` (selector, radar antes/después, acciones) y, al final, «Llévatelo impreso»
     (ex `cuadernillo`, selector + botón PDF). Visible: selector y resultado. A «Ver detalle»: los tres párrafos de
     «¿Cómo lee esta calculadora el futuro?», la nota de transparencia y la descripción larga del cuadernillo.
4. Bloque de fuentes único con los seis pies actuales, sin recortar ninguno.

**Sobre unir los selectores.** La idea natural es que el territorio elegido en «Mi barrio» quede elegido en
«Comparar», «Con el plan» y el cuadernillo. **Hoy no se puede sin inventar una correspondencia**: las cuatro
herramientas leen cuatro registros con nombres y poblaciones que no cuadran (§4, discrepancia 1). Propuesta en dos
fases:

- **Fase 1 (ahora):** una vista, cuatro pestañas, pero cada pestaña conserva su propio selector y lleva una línea
  visible «Esta herramienta usa otro registro de unidades vecinales (ver discrepancia)». Solo se sincronizan las que
  leen `UV_DATA` (ficha, tabla y comparador: elegir en la ficha preselecciona el primer territorio del comparador y
  resalta la fila).
- **Fase 2 (cuando SECPLAC fije el registro oficial):** un solo selector para todo y un solo mapa (ver abajo).

### Vista 2 · `ict-espacios-publicos` · «Espacios públicos»

Pregunta: **¿En qué estado están las plazas, parques y espacios públicos?** Se mantiene como vista propia: su
herramienta (mapa con panel lateral, filtros cruzados entre tarjetas, mapa, gráficos y catastro) es demasiado densa
para ser una pestaña de otra vista.

Orden: molde → un párrafo de encabezado (los otros dos van a detalle) → hero con ICT promedio + 5 tarjetas por estado
+ franja de zonas → pestañas propias existentes (Mapa, Análisis, Priorización, Catastro) → «Lectura del diagnóstico»
→ llamada al PDF del informe → fuentes. A «Ver detalle» (agregar en `CAPAS_DETALLE`): `#ict-metodologia`,
`#ict-agrupaciones`, `#ict-glosario`, bloque de tipologías, hallazgos, `#ict-comparativa` y las «6 líneas de
intervención» (quedan sus seis títulos visibles y el texto de cada tarjeta plegado). No se mueve el mapa: es el cambio
de menor riesgo del grupo.

### Vista 3 · `seguridad-publica` · «Seguridad pública»

Pregunta: **¿Qué delitos se registran en Rengo, cómo evolucionan y dónde están los focos?** Queda sola porque su fuente
(Ley STOP), su unidad (registros policiales) y su eje en la nota de sección (`eje:1`, l. 40917) son distintos de los
de tránsito. Visible: lectura de apertura, KPI, ranking por categoría, evolución anual, composición y las 6 lecturas.
A «Ver detalle»: serie semanal, umbral z, estacionalidad, los 6 nudos críticos (queda el título de cada uno), líneas
de acción y la tabla de indicadores. La nota de fuente queda completa a la vista.

### Vista 4 · `seguridad-vial` · «Tránsito y movilidad»

Pregunta: **¿Cuánto crece el tránsito en Rengo, dónde ocurren los siniestros y qué se propone?** Las dos vistas
comparten corredor, molde, clases `.sv-*` y eje en la nota de sección (`eje:4` en ambas), y la recomendación 5 de
movilidad ya remite a seguridad vial.

Se usa `#seguridad-vial` como anfitriona (su módulo toma `SEC=getElementById('seguridad-vial')` y tiene más
entradas). Pestañas: **Siniestros** (por defecto; KPI, mapa `#svMap`, corredor crítico, 6 lecturas) y **Flujos y red
vial** (contenido de `movilidad-vial` dentro de un `div id="movilidad-vial"`: cifras, gráfico TMDA, línea temporal,
tabla TMDA). A «Ver detalle» en cada pestaña: gráficos secundarios (tipo, severidad, causa, estacionalidad;
composición, brecha de emisiones, demanda por estación), análisis, carteras de proyectos, matriz de indicadores,
«Desafíos nacionales e internacionales» y las 8 referencias APA. Una sola «Esta sección en breve» con una cifra de
cada pestaña; los dos pies de fuente se conservan completos.

Alternativa discutible: una sola vista «Seguridad y movilidad» con tres pestañas (delitos, siniestros, flujos). No la
recomiendo: mezcla fuentes y ejes distintos y deja una vista de más de 6.000 palabras.

### Un mapa compartido: evaluación

Los cuatro mapas del grupo (`#mapContainer`, `#tpMap`, `#ictMap`, `#svMap`) son instancias Leaflet independientes,
cada una con su arranque, su leyenda y su cerrojo.

- **`#mapContainer` + `#tpMap` → candidatos a un solo mapa** (fase 2): ambos muestran toda la comuna, usan teselas de
  `tile.openstreetmap.org`, están en la lista `FIT` de encuadre comunal (l. 49080) y la ficha ya trae ICP e ICT. Un
  mapa con capas Población / Inversión BIP / Proyectos BIP / Vulnerabilidad ICP / Espacios ICT / Siniestros ahorraría
  una instancia. **Pero hoy dibujaría dos juegos de puntos para el mismo lugar**: 25 centroides de `UV_DATA` y 24 de
  `CENSO_LOCALIDADES_GEO`, con coordenadas distintas (discrepancia registrada `localidades-coordenadas-osm`, que
  documenta diferencias de hasta 5,6 km en Camarico). Por eso en fase 1 cada uno sigue en su pestaña.
- **`#ictMap` y `#svMap` → no compartir.** Tienen controles propios que no encajan en un mapa genérico: panel
  lateral, macrosectores, círculos de zona y vínculo con el catastro (`ictMap`); filtro por año, mapa de calor y
  contorno comunal (`svMap`). Se enlazan desde la ficha («Ver espacios en el mapa del catastro», «Ver siniestros»).

---

## 3. Tabla de redirecciones

| `#id` antiguo | `#id` nuevo (pestaña o bloque) |
|---|---|
| `#mapa` | `#mapa` (pestaña Mi barrio) — sin cambio |
| `#territorio` | `#mapa/comparar` (bloque tabla de territorios) |
| `#comparador-uv` | `#mapa/comparar` (bloque «Comparar dos») |
| `#territorios-prioritarios` | `#mapa/prioridades` |
| `#calculadora-uv` | `#mapa/con-el-plan` |
| `#cuadernillo` | `#mapa/con-el-plan` (bloque «Llévatelo impreso») |
| `#ict-espacios-publicos` | `#ict-espacios-publicos` — sin cambio |
| `#ict-metodologia`, `#ict-agrupaciones`, `#ict-glosario`, `#ict-comparativa` | mismo id, dentro de «Ver detalle» (debe abrirse al llegar) |
| `#seguridad-publica` | `#seguridad-publica` — sin cambio |
| `#seguridad-vial` | `#seguridad-vial/siniestros` |
| `#movilidad-vial` | `#seguridad-vial/movilidad` |

Cómo hacerlo con lo que ya existe: el motor de vistas acepta `#seccion/subestado` y llama a
`window.__pvSub[seccion].aplicar(sub)` (l. 40312–40384); hay que registrar `__pvSub['mapa']` y
`__pvSub['seguridad-vial']` (activar pestaña y devolver la pestaña activa en `estado()`). Para los ids antiguos se
propone una tabla de alias (`#territorio` → `mapa/comparar`, etc.) que `PV.go`, el oyente de clics de `a[href^="#"]`
y la lectura del hash inicial consulten **antes** de buscar el elemento. Conviene además dejar el id antiguo en el
contenedor de cada pestaña (lo exigen selectores existentes, ver §5), pero el alias debe resolverse primero: si no,
`go()` encuentra el `div` oculto y hace scroll a un elemento invisible.

Entradas que apuntan a estos ids y que la tabla de alias debe cubrir (conteo en el código): `href` directos
(`#mapa` 3, `#territorio` 4, `#comparador-uv` 1, `#cuadernillo` 2, `#ict-espacios-publicos` 6, `#seguridad-vial` 3,
`#seguridad-publica` 1, `#movilidad-vial` 1, `#territorios-prioritarios` 1), respuestas del asistente con `sec:'…'`,
el buscador (l. 30556), los títulos de sección (l. 28798, 28812), los iconos del menú (l. 7320–7330), las «rutas
relacionadas» (l. 43500–43517), la nota de sección (l. 40915–40965), `MOLDE_SECCIONES` y `POR_VISTA`.

---

## 4. Riesgos y dudas

### Cifras que no coinciden (con las dos fuentes)

1. **Cuatro registros territoriales, no tres.** La discrepancia `uv-tres-registros` (l. 45171) dice que el cuadernillo
   y la calculadora usan «el otro» registro. En el código son dos registros distintos:
   - `UV_DATA` (l. 22376; usan `mapa`, `territorio`, `comparador-uv`): 25 filas, población que suma **65.786**.
   - `CUV_UVS` (l. 27292; usa `calculadora-uv`): 21 UV, suma **34.927**.
   - `UV_CUADERNILLO` (l. 34181; usa `cuadernillo`): 21 UV con otros nombres (UV Libertad, UV Ferrocarril…), suma
     **59.554**.
   - `CENSO_LOCALIDADES_GEO` (l. 26457; usa `territorios-prioritarios` y el ICP de la ficha): 24 localidades, suma
     **60.478**.
   - Censo comunal 2024: **63.620** (`RESUMEN_ITEMS`, l. 22762; total de la tabla comparativa de
     `ict-espacios-publicos`).
   Ejemplos del mismo lugar: La Chimba 1.340 (`UV_DATA`, UV-14) frente a 600 (`CUV_UVS`, UV-16, y
   `UV_CUADERNILLO`); Las Pataguas 1.110 (UV-15) frente a 216 (UV-17); Esmeralda rural con 2.650 (`UV_DATA`, UV-13),
   urbana con 2.693 (`CUV_UVS`, UV-07) y urbana con 5.840 (`UV_CUADERNILLO`); Popeta 1.320 (sin UV) frente a 620
   (`CUV_UVS`, UV-13) y 1.240 (`UV_CUADERNILLO`). **Propuesta:** anotar en `discrepanciasDatos` que son cuatro y que
   el cuadernillo lee `UV_CUADERNILLO`. Es el principal impedimento para una ficha de barrio con un solo selector.
2. **NNA como 25,5% fijo.** La discrepancia `poblacion-uv-data-no-censal` (l. 46664) indica que en `UV_DATA` NNA es
   un 25,5% fijo y que la ficha de `mapa` dejó de mostrarlo en v45.357. Pero `territorio` sigue con la columna NNA
   (total 16.781) y `comparador-uv` la muestra en las tarjetas y como eje del radar («NNA/Pob%»), que resulta igual
   para todos los territorios. Al fusionar hay que aplicar el mismo criterio a las tres (decisión del municipio; no
   se elimina el dato sin acuerdo).
3. **ICT promedio y zonas dentro de la misma vista `ict-espacios-publicos`.** `MOLDE_SECCIONES` da **48/100** y
   **25/100** en el rural disperso; la tabla comparativa escrita en el HTML (`#ict-comparativa`, l. 11416–11481) da **~47** comunal y
   **35** en el rural disperso, y la lectura dice «47/100». Con la fórmula del propio código (`ictGetZona` +
   `ictGICT` sobre los 65 `ICT_ESPACIOS`, que alimentan la franja de zonas) resultan: comuna 48; Centro Urbano 41
   espacios e ICT 47; Periferia Urbana 2 y 62; Localidades 19 y 54; Rural Disperso 3 y 25. La tabla escrita dice 21,
   19, 16 y 9 espacios con ICT 62, 48, 42 y 35. Además conviven dos zonificaciones: 5 agrupaciones del informe
   (15, 15, 15, 12 y 8 espacios) y 4 zonas por distancia. No registrado; proponer entrada `ict-zonas-tabla-vs-calculo`.
4. **Espacios ICT: 65, 56 y 75.** 65 en el catastro (`ICT_ESPACIOS`, 65 registros). 56 en la fuente de `cuadernillo`
   (registrado como `ict-56-65`), en las palabras clave del asistente (l. 31247) y en el registro de cambios (l. 33001,
   33324). Nuevo: los campos `espacios` de `UV_CUADERNILLO` suman **75**. Y `CUV_UVS` trae un `ict` por UV, aunque
   `ICT_ESPACIOS` no tiene campo de unidad vecinal (comentario de l. 44075): no se sabe de dónde salen.
5. **`movilidad-vial` contra sí misma.** Eje Rosario–Rengo 2015: **5.505** en la idea fuerza y la línea temporal,
   **5.504** en la tabla, en `VIAL_DATA` y en `#mvTmdaDesc`. Emisiones de pesados: **19–38%** en cifras, análisis,
   indicadores y `MOLDE_SECCIONES`, **16–33%** en la recomendación 3 (l. 12336). Proyección 2035 del eje principal:
   **~14.600** en la línea temporal, **~14.580** en la tabla. No registrado.
6. **Calculadora: 225 o 30 acciones.** El encabezado y `MOLDE_SECCIONES` dicen que cruza «225 acciones priorizadas»;
   el modelo `CUV_ACCIONES` tiene **30** («30 acciones de mayor impacto territorial», comentario de l. 27315). Su
   fuente cita «MBHT v5 (665 manzanas)», mientras el Censo del portal usa 826 manzanas (tema del grupo B,
   `mbht-poblacion-distritos`).
7. **Cuadernillo: lo que promete frente a lo que genera.** El texto ofrece «Documento ejecutivo de 4 páginas» y
   «ranking comparativo con otras UV»; `_renderCuadernilloPDF` arma una sola página (no llama a `addPage`) y no
   incluye ranking. No es una cifra de fuente, pero no debería pasar tal cual a la vista fusionada sin revisión.
8. **VIF en tres cifras.** `seguridad-publica`: 584 registros en 2025 y 1.947 en 2023–2026 (Ley STOP). `foda`
   (l. 15371), `matriz` (l. 16060) y `ARGUMENTOS` (l. 22665): 426 casos. Asistente (l. 31041, 31151) y `_POL`
   (l. 34551): 608 casos anuales. Son fuentes y unidades distintas (registros policiales frente a casos CEAD), pero se
   leen como el mismo dato. Proponer entrada `vif-cifras-por-fuente`.
9. **Ejes en las tarjetas de ICT y en las notas de sección.** Las «6 líneas de intervención» rotulan «Eje 5 · Medio
   Ambiente & Sostenibilidad», «Eje 5 · Desarrollo Rural Territorial» y «Eje 6 · Gobernanza Territorial»; la nota de
   sección asigna `eje:3` a `ict-espacios-publicos`, `mapa` y `territorio`, y `eje:1` a `seguridad-publica`, mientras
   `EJES` (l. 22324–22365) numera Seguridad como 5. Ya está cubierto por `ejes-nomenclatura`: **no se renombra**, se
   espera la lista de SECPLAC.
10. **Proyectos BIP: 195 frente a 1.182.** La tabla de `territorio` suma 195 proyectos y 97.014 millones (de
    `UV_DATA`); el resumen dice «1.182 Proyectos BIP Históricos» y «$97.000M». No es contradicción (195 son los que
    tienen territorio), pero la ficha fusionada debe decirlo junto a la cifra.

### Datos que podrían perderse al mover

- La nota de escala de la tabla (l. 43920) y la ficha territorial se inyectan buscando `#territorio` y `#mapa`: si
  cambia el contenedor, desaparecen sin error.
- Las capas `data-capa="detalle"` se marcan por id de sección en `CAPAS_DETALLE`: las vistas fusionadas necesitan
  entradas nuevas o el detalle queda a la vista.
- Los seis pies de fuente de la vista 1 y los dos de la vista 4 deben pasar completos al bloque de fuentes único.

### Riesgos técnicos de mover mapas

- **Mapas creados ocultos quedan en 0 × 0.** El motor de vistas llama a `invalidateSize` solo al cambiar de vista
  (l. 40356–40370), y el bloque «Arranque de los mapas» (`__mapasPortal`, `revisar()`, l. 48090–48260) solo al abrir
  vista o cambiar el tamaño. **Un cambio de pestaña dentro de la vista no dispara nada.** `ict-espacios-publicos` ya
  lo resuelve en `ictSwitchTab` (`invalidateSize` a los 60 ms); las pestañas nuevas de las vistas 1 y 4 deben hacer lo
  mismo para `#mapContainer`, `#tpMap` y `#svMap`, o emitir un evento que `revisar()` escuche.
- **Arranque perezoso que deja de dispararse.** `seguridad-vial`, `seguridad-publica`, `movilidad-vial` e ICT se
  inician con `IntersectionObserver` sobre su sección, más `hashchange` que compara con `'#seguridad-vial'`,
  `'#movilidad-vial'`, etc. Dentro de una pestaña oculta (`display:none`) el observador no se activa, y con el
  subestado la dirección pasa a ser `#seguridad-vial/movilidad`, así que la comparación exacta falla. Los gráficos de
  movilidad no son mapas: no los cubre `__mapasPortal`. Hay que iniciar al activar la pestaña.
- **Gráficos Chart.js en pestañas ocultas** se crean con tamaño cero: radar de `comparador-uv`, gráfico de la
  calculadora y los 4 de movilidad necesitan `resize()` al mostrarse.
- **`POR_VISTA['calculadora-uv'] = ['initCUV']`** (l. 39992) inicia la calculadora al abrir *su* vista. Fusionada, ese
  id deja de ser vista: hay que mover `initCUV` a `POR_VISTA['mapa']` o a la activación de la pestaña.
- **Selectores atados al id de la sección:** `#ict-espacios-publicos .ict-tab-btn` y `.ict-tab-panel` (l. 27672–27673,
  28103), CSS `#seguridad-publica{--sv-*}` (l. 12004), `#movilidad-vial{--sv-*}` y `.sr-only` (l. 12227–12228),
  `#svMap` con alto fijo 540/420 px (l. 11712, 11751). Los estilos `.sv-*` que usan seguridad pública y movilidad están
  en el bloque de estilos de `seguridad-vial`: no se puede separar ese bloque.
- **El pulido común de rótulos y leyendas plegables** (`pulir`, `plegable`, `ordenarRotulos`) se aplican
  por contenedor; `cont.id === 'ictMap'` tiene trato especial (l. 48238). Renombrar contenedores rompe esos casos.

### Decisiones que necesitan al municipio

- Cuál es el registro oficial de unidades vecinales (`UV_DATA`, `CUV_UVS`, `UV_CUADERNILLO` o la capa censal).
- Si se sigue mostrando NNA por territorio mientras sea un porcentaje fijo.
- Cuál es la tabla por zona válida del ICT (la escrita o la calculada) y qué zonificación se usa (5 agrupaciones o 4
  zonas).
- Si la calculadora debe decir 30 acciones modeladas en vez de 225.

---

## 5. Esfuerzo de implementación y dependencias JS

| Vista resultante | Esfuerzo | Por qué |
|---|---|---|
| 1. `mapa` · Tu barrio o localidad | **Alto** | Seis módulos, dos mapas, tres registros de datos, alias de ids, `__pvSub`, inicio por pestaña, `POR_VISTA` |
| 2. `ict-espacios-publicos` | **Bajo** | No se mueve HTML con scripts; solo entradas en `CAPAS_DETALLE` y apertura del detalle al llegar por ancla |
| 3. `seguridad-publica` | **Bajo** | Solo capas de detalle |
| 4. `seguridad-vial` · Tránsito y movilidad | **Medio** | Mover `movilidad-vial` dentro de la sección, pestañas, inicio de gráficos y `invalidateSize` de `#svMap` al cambiar de pestaña |

Orden sugerido: 2 y 3 (bajo riesgo) → 4 → 1 en fase 1 → 1 en fase 2 cuando exista el registro oficial.

### Funciones y estructuras de las que depende cada vista actual

- **`mapa`:** `renderMap`, `updateMapMarkers`, `mapSizeRefs`, `updateMapLegend`, `setMapLayer` (globales
  `mapInstance`, `mapMarkers`, `currentMapLayer`, `mapLegendDiv`), datos `UV_DATA`. Módulo de ficha (l. 44060–44540):
  `montar`, `ficha`, `sintesis`, `icpDe`, `espaciosDe`, `volar`, `engancharMarcadores`, `envolverRedibujo`
  (necesita `#mapa`, `.map-wrap`, `.map-controls`, `CENSO_LOCALIDADES_GEO`, `ICT_ESPACIOS`). Registro
  `declarar('mapContainer','renderMap')` (l. 48153), `mapasMetadata.mapContainer` (l. 43028), lista `FIT`
  (l. 49080), nota de precisión (l. 49196), paso del tour con destino `#mapContainer` (l. 30467).
- **`territorios-prioritarios`:** módulo autocontenido l. 43180–43430 (`window.territoriosPrioritarios` con
  `joinRadiusKm` y `topPrioritario`, `assign`, `computeICTContext`, `computeSinContext`, `buildMap`, `pintarLeyenda`,
  `renderIntro`, `renderRanking`, `init`), `fetch('seguridad-vial.json')`, `__mapasPortal['tpMap']`, `M.tpMap`
  (l. 48503), CSS de capas (l. 49018).
- **`territorio`:** `renderUV` (llamada en el lote de l. 28946), `fillUVBody`, `sortUV`, `uvFilterFn`,
  `filterUVTable`, `filterUVTipo`, `getUVSorted` (globales `uvSortCol`, `uvSortAsc`, `uvFilterTipo`); nota de escala
  (l. 43920, busca `#territorio .uv-table`).
- **`comparador-uv`:** `initComparadorUV` (llamada en l. 33198), `renderComparadorUV`, `radarUVChart` (Chart.js),
  ids `compUV1`, `compUV2`, `compCard1`, `compCard2`, `chartRadarUV`.
- **`calculadora-uv`:** `CUV_UVS`, `CUV_ACCIONES`, `initCUV` (vía `POR_VISTA`), `renderCUV`, `_cuvChart`; ids
  `cuvSelector`, `cuvReset`, `cuvResultado`.
- **`cuadernillo`:** `UV_CUADERNILLO`, `generarCuadernillo`, `_renderCuadernilloPDF`, `_cuaOcupado`,
  `_initCuadernillo` (l. 34420), carga diferida de jsPDF desde CDN, `showToast`; ids `cuaUV`, `cuaBtn`,
  `cuadernilloRender`.
- **`ict-espacios-publicos`:** `ICT_ESPACIOS`, `ICT_SCORE`, `ICT_REFS`, `ICT_ZONAS`, `ictGetZona`, `ictGICT`,
  `ictInit` (observador sobre la sección y `declarar('ictMap','ictInit')`), `ictInitMap`, `ictSwitchTab`,
  `ictApplyAll`, `ictInitCharts`, `ictUpdateCharts`, `ictRenderPrioridad`, `ictRenderCatastro`, `ictRenderTable`,
  `ictRenderCards`, `ictOpenPanel`, `ictGoToCatastro`, `ictToggleMacro`, `ictToggleZonaCircles` y demás `ict*`
  (l. 27464–28110); `mapasMetadata.ictMap`, también leído por el mapa del caso en `#matriz` (l. 45758).
- **`seguridad-vial`:** módulo l. 11820–11998 (`init`, `renderKPIs`, `charts`, `legend`, `cartera`,
  `renderAnalisis`, `buildMap`, `bindMapControls`, `loadHeat`, `updateHeat`, `applyFilter`, `waitLeaflet`, `show`),
  `fetch('seguridad-vial.json')` y `fetch('rengo-limite.geojson')`, `__mapasPortal['svMap']`, oyentes de
  `hashchange` y de clic en `a[href="#seguridad-vial"]`, exclusión en el encuadre (l. 49095).
- **`seguridad-publica`:** módulo l. 12096–12215 (`init`, `renderKPIs`, `charts` con 6 gráficos, `renderAnalisis`,
  `renderCartera`, `show`), observador y `hashchange` con `'#seguridad-publica'`; depende del CSS `.sv-*`.
- **`movilidad-vial`:** `window.VIAL_DATA` (l. 12382) y módulo l. 12384–12445 (`init`, `charts` con 4 gráficos,
  `show`), observador y `hashchange` con `'#movilidad-vial'`; depende del CSS `.sv-*` y de `#movilidad-vial{--sv-*}`.
