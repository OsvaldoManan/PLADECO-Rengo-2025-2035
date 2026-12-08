# Grupo B · Población y comuna

Propuesta de reorganización (no implementada). Rama `mejora-visual`, v45.387, 08-12-2026. Números de línea de
`Portal_PLADECO/index.html` en esta versión. Palabras «antes» tomadas de `inventario-vistas.tsv`; las de «después» son
estimaciones hechas contando el texto estático de cada bloque.

Vistas del grupo (9 vistas, 13.193 palabras visibles según el inventario):

| Vista | Cap. | Palabras | Gráficos | Mapas | Tablas |
|---|---|---|---|---|---|
| `ficha-comunal` | II | 940 | 5 | 0 | 0 |
| `censo` | II | 2.030 | 7 | 1 | 3 |
| `comparador` | II | 647 | 0 | 0 | 1 |
| `mbht-bienestar` | III | 5.696 | 2 | 1 | 1 |
| `analisis-estrategico-censo` | III | 1.103 | 6 | 0 | 5 |
| `proyeccion-poblacion` | III | 1.745 | 9 | 0 | 1 |
| `desigualdad` | III | 391 | 2 | 0 | 0 |
| `territorial-adv` | III | 270 | 4 | 0 | 0 |
| `antes-despues` | IX | 371 | 0 | 0 | 0 |

---

## 1. Qué hay hoy

**`censo` · Censo Nacional de Población y Vivienda 2024** (línea 9596). Responde «¿cuántos somos, cómo vivimos y dónde
están las carencias?». Público: vecinos y Concejo. Tiene dos mitades: (a) demografía y vivienda: 6 KPI (`#censoKPI`),
dona urbano-rural, migración por nacionalidad, pirámide de 7 tramos, mini-barras etarias, recuadro «El envejecimiento
que ya llegó» (índice 35 → 53,8 → 72,1 → 100), dona de tipos de vivienda, KPI de vivienda, anillos de servicios básicos,
educación y empleo; (b) «¿Dónde hay más necesidades en Rengo?»: ranking ICP de 15 localidades, brechas urbano-rural de
7 índices, mapa de calor, mapa Leaflet `#mapCensoVuln`, composición del ICP y ficha metodológica de los índices.
**Se repite:** la mitad (b) duplica casi entera `analisis-estrategico-censo` (Tabla 4 brecha urbano-rural, Tabla 5
Top 15, heatmap `#anestHeatmap`, composición `#anestChartCompos`); el recuadro de envejecimiento repite
`proyeccion-poblacion` (KPI «96,8», Gráfico 5); los KPI de población, viviendas, hogares, servicios y escolaridad
son la columna «2024» de `antes-despues`.

**`ficha-comunal` · Diagnóstico económico, laboral y de inversión** (línea 9350). Responde «¿de qué vive Rengo y cuánto
empleo e inversión hay?». Público: Concejo y técnicos. Bloques: héroe con 3 cifras (63.620 hab., 4.439 empresas,
US$ 208M), franja de 6 indicadores, 3 focos, 5 tarjetas con gráfico (sexo, mercado laboral, tejido empresarial,
vacantes BNE, inversión 2025-2029), «puente» de 6 tarjetas a ejes, lectura y fuentes. **Se repite:** demografía
(63.620, 30.925/32.695, 13,8% de 65+) con `censo`; 4.439 empresas con `comparador` («Rengo en el contexto regional»).

**`comparador` · Comparador con comunas vecinas** (línea 9789). Responde «¿dónde está Rengo frente a sus vecinas y la
región?». Público: Concejo. Herramienta: selección de 2 a 5 comunas (`#compGrid`), tabla de 6 indicadores
(`#compTable`), análisis automático (`#compInsight`); luego 6 tarjetas regionales (empresas, CPLT 97,89%, PACCC,
captación 6,28%, IIGAM 15/33, materialización 30,7%) y lectura. **Se repite:** 4.439 empresas con `ficha-comunal`;
población y ruralidad de Rengo con `censo`.

**`antes-despues` · Rengo: antes y después** (línea 21075, capítulo IX). Responde «¿qué cambió entre los censos 2017 y
2024?». Público: vecinos. Un solo bloque generado (`#comparadorGrid`, `renderAntesDespues`): 7 indicadores
demográficos y 7 de servicios con valor 2017, valor 2024 y variación; fuente y enlaces relacionados. **Se repite:**
toda la columna 2024 está en `censo`; está aislada en el capítulo IX, lejos del censo (II).

**`proyeccion-poblacion` · Proyección de población 2024-2035** (línea 13864). Responde «¿cuántos seremos en 2035 y con
qué estructura?». Público: técnicos y Concejo. Aviso metodológico, 4 KPI (69.631; 96,8; +30,9%; 0,83%), 9 gráficos
(trayectoria con escenarios, 5 métodos, estructura etaria, dependencia, envejecimiento, serie INE, variación e IE
distrital, evolución etaria), 4 hallazgos, 5 recomendaciones, galería de 10 figuras y 6 mapas, descarga del informe
(PDF 5,5 MB, XLSX). **Se repite:** índice de envejecimiento 72,1 y 8.796 personas de 65+ con `censo`; serie de censos
2002/2017/2024 con `antes-despues` (con cifras distintas, ver §4).

**`analisis-estrategico-censo` · Análisis estratégico multidimensional** (línea 13558). Responde «¿dónde se concentra la
vulnerabilidad, a escala de manzana?». Público: técnico. Intro y 4 cifras (63.620/79,9%; 826 manzanas; +38,7%;
2,74×), 5 pestañas propias (Metodología, Resultados generales, Análisis por índice, Top 15 localidades,
Recomendaciones) con 5 tablas y 6 gráficos, bibliografía plegada y bloque «6 estrategias PLADECO activadas».
**Se repite:** con la mitad (b) de `censo` (ver arriba); la ficha metodológica de `censo` resume la Tabla 1.

**`desigualdad` · Diferencias entre localidades** (línea 14470). Responde «¿se ha repartido la inversión de forma
pareja?». Público: Concejo. 12 tarjetas de concentración (`#ineqGrid`: Gini, CR3/CR5, HHI, razones rural/urbano y
4 indicadores del plan), dona de 1.182 proyectos BIP por sector, gráfico de identidad local (encuesta n=119 y NNA
n=21). **Se repite:** inversión BIP por localidad con `territorial-adv`; el gráfico de identidad es una «voz»
(tema del grupo D); «Dependencia FNDR 54,4%» también está en el dashboard (línea 9223) y en metas (línea 22702).

**`territorial-adv` · ¿Viven igual en la ciudad y en el campo?** (línea 14493). Responde «¿qué separa a lo urbano de lo
rural?». Público: vecinos. Comparación urbano/rural (`#urCompare`), burbujas inversión vs proyectos, inversión per
cápita, proyectos por 1.000 hab., población por localidad; todo desde `UV_DATA`. **Se repite:** brecha urbano-rural con
`censo` (b) y `analisis-estrategico-censo` (Tabla 4), pero con otra base de población (ver §4).

**`mbht-bienestar` · Matriz de Bienestar Humano Territorial** (línea 12447). Responde «¿cómo se distribuye el bienestar
entre manzanas y distritos?». Público: técnico. Héroe con 5 cifras (665 manzanas, 63.620, 583 km², 4 dimensiones,
0,627), composición por dimensión, radar y quintiles, 4 fichas de dimensión, top/bottom 5 manzanas, tabla de 11
distritos, mapa `#mbhtMap` con ficha `.map-meta`, articulación con ejes, 6 recomendaciones `.mbht-rec-card`,
Agenda 2030 y descargas. Ya tiene capas marcadas (`docs/capas-detalle-c3.md`: ~1.800 visibles sin detalle).
**Se repite:** brecha urbano-rural (otra metodología) con `analisis-estrategico-censo`; recomendaciones de
conectividad rural, cuidados y observatorio de datos que también aparecen en `analisis-estrategico-censo` («6
estrategias») y `proyeccion-poblacion` (recomendaciones 2 y 5).

---

## 2. Propuesta

De 9 vistas a **4**. Las vistas que reciben a otras conservan su `#id` (son las más enlazadas: `censo` tiene 8 `href`
y 29 menciones en el código), y las vistas absorbidas pasan a ser pestañas o bloques cuyo contenedor conserva el
`#id` antiguo.

| Resultado | Vista anfitriona (`#id`) | Absorbe | Capítulo de llegada (§5) |
|---|---|---|---|
| 1. Población de Rengo | `censo` | `antes-despues`, `proyeccion-poblacion`, recuadro de envejecimiento | 2 · Rengo en datos |
| 2. Economía, empleo y posición regional | `ficha-comunal` | `comparador` | 2 · Rengo en datos |
| 3. Brechas entre localidades | `analisis-estrategico-censo` | mitad (b) de `censo`, `desigualdad`, `territorial-adv` | 3 · Tu territorio |
| 4. Bienestar territorial (MBHT) | `mbht-bienestar` | nada; solo se compacta | 3 · Tu territorio |

`mbht-bienestar` no se fusiona: usa otra unidad (665 manzanas, 11 distritos), otra metodología (UAI · SUBDERE ·
SPD) y su propio mapa y descargas. Meterla como pestaña de «Brechas» mezclaría dos índices (ICP y BHT) con escalas
opuestas (en el ICP 1 es peor; en el BHT 1 es mejor), lo que confunde al vecino.

### 2.1 Población de Rengo (`#censo`)

**Pregunta:** ¿cuántos somos, cómo cambiamos desde 2017 y cuántos seremos en 2035?

Orden de bloques:

1. Molde «Esta sección en breve» con 3 cifras (las del molde actual de `censo`: 63.620; 1.568 viviendas desocupadas;
   5,3% de hacinamiento) y la pregunta.
2. Pestañas:
   - **Hoy · Censo 2024** (por defecto): 6 KPI, dona urbano-rural, pirámide, composición etaria, vivienda (dona + KPI),
     servicios básicos, educación y empleo. Visibles. Migración por nacionalidad pasa a «Ver detalle».
   - **Cambio 2017-2024** (`#antes-despues`): la grilla de 14 indicadores tal cual, con una nota visible que remita a la
     discrepancia de la población 2017 (§4, D1). Introducción larga y fuentes al pie.
   - **Hacia 2035** (`#proyeccion-poblacion`): aviso metodológico (2 frases visibles, el resto a detalle), 4 KPI,
     Gráfico 1 (trayectoria con escenarios), Gráfico 5 (envejecimiento) y Gráfico 9 (evolución etaria) visibles;
     4 hallazgos visibles. A «Ver detalle»: Gráficos 2, 3, 4, 6, 7 y 8 con sus textos, las 5 recomendaciones, la galería
     de 16 figuras y mapas. La descarga del informe (PDF y XLSX) queda visible como un botón.
3. **Envejecimiento** (bloque único, visible bajo las pestañas): reúne el recuadro «El envejecimiento que ya llegó» de
   `censo` (35 → 53,8 → 72,1; 8.796 personas de 65+; +2.061; 40 min al CESFAM) y el KPI 96,8 de la proyección. Debe
   mostrar las dos cifras de 2035 mientras no se resuelva la diferencia (§4, D2), sin elegir una.
4. Lectura del diagnóstico (la de `censo`, visible) y fuentes de las tres vistas, unidas en un solo `.sec-fuente` sin
   quitar ninguna.

### 2.2 Economía, empleo y posición regional (`#ficha-comunal`)

**Pregunta:** ¿de qué vive Rengo y cómo se compara con sus vecinas y la región?

1. Molde con las 3 cifras actuales de `ficha-comunal`.
2. Pestañas:
   - **Economía y empleo** (por defecto): héroe, franja de 6 indicadores y las 5 tarjetas con gráfico, visibles. Los
     «3 focos» se reducen a la línea de títulos. El «puente» de 6 tarjetas a ejes va a «Ver detalle» (es argumental y
     enlaza a `#matriz`).
   - **Frente a la región** (`#comparador`): herramienta de comparación (grilla, tabla, análisis) y las 6 tarjetas
     regionales visibles; la lectura del contexto, visible.
3. Lectura del diagnóstico de `ficha-comunal` y fuentes de ambas vistas (sumando la nota «cifras aproximadas» del
   comparador).

La franja demográfica de la ficha (63.620, 30.925, 32.695, 13,8%) no se borra, pero conviene que enlace a la pestaña
«Hoy» de `#censo` en vez de duplicar el gráfico de sexo (decisión de diseño; no cambia cifras).

### 2.3 Brechas entre localidades (`#analisis-estrategico-censo`)

**Pregunta:** ¿qué localidades tienen más carencias y cómo se ha repartido la inversión entre ellas?

1. Molde con las 3 cifras actuales de `analisis-estrategico-censo` (0,210; 0,493/0,073; 826 manzanas).
2. Pestañas (se reusan las 5 actuales y se agregan 2):
   - **Resumen** (nueva, por defecto): 4 cifras del encabezado, mapa `#mapCensoVuln` (traído de `censo`), ranking ICP
     (`#censoVuln`) y las 5 conclusiones (hoy al pie de «Recomendaciones»). Visibles.
   - **Vulnerabilidad por índice**: hoy «Resultados generales» + «Análisis por índice». Tablas 2-4 y gráficos visibles;
     brechas urbano-rural de `censo` (`#censoBrechas`) a «Ver detalle» hasta resolver D6.
   - **Top 15 localidades**: Tabla 5, composición, heatmap y burbujas. El heatmap y la composición de `censo`
     (`#censoHeat`, `#censoCompos`) quedan en «Ver detalle» como «versión del capítulo Censo» hasta que SECPLAC
     resuelva D5 y D6; recién entonces se podría dejar una sola copia.
   - **Inversión por localidad** (nueva, `#desigualdad`): 12 tarjetas de concentración y dona BIP por sector.
   - **Ciudad y campo** (nueva, `#territorial-adv`): comparación urbano/rural, burbujas, per cápita, densidad,
     población por localidad, con la nota de D7 visible.
   - **Metodología**: Tabla 1, rangos, ficha metodológica de `censo` y bibliografía (todo a «Ver detalle» salvo un
     párrafo).
   - **Recomendaciones**: 6 recomendaciones y el bloque «6 estrategias PLADECO activadas», ambos a «Ver detalle»,
     con una línea visible por estrategia.
3. Fuentes de las cuatro vistas reunidas.

El gráfico «Identidad local percibida» (`#chartIdentity`, encuestas n=119 y n=21) es una voz, no una brecha. Se
propone moverlo al grupo D («Lo que dijo la comunidad»); si el grupo D no lo recibe, queda en «Ver detalle» de la
pestaña «Inversión por localidad». No se elimina.

### 2.4 Bienestar territorial (MBHT) (`#mbht-bienestar`)

**Pregunta:** ¿cómo se distribuye el bienestar entre manzanas y distritos?

Se mantiene la vista y se aplican las capas ya marcadas (`.map-meta`, `.mbht-rec-card`) más tres bloques nuevos a
«Ver detalle»: articulación MBHT ↔ PLADECO, Agenda 2030 y top/bottom 5 manzanas. Visible: héroe y 5 cifras,
composición por dimensión, radar y quintiles, 4 fichas de dimensión (solo título, media y una frase), tabla de
distritos, mapa y descargas. Agregar al pie un enlace a «Brechas entre localidades» explicando que son índices
distintos.

### 2.5 Palabras visibles antes y después (estimación)

«Al abrir» = texto que se ve al entrar, sin pulsar pestañas ni «Ver detalle». «Con pestañas» = suma de todas las
pestañas, sin «Ver detalle».

| Vista resultante | Antes (inventario) | Después, al abrir | Después, con pestañas |
|---|---|---|---|
| Población de Rengo | 4.146 (censo 2.030 + antes-despues 371 + proyección 1.745) | ~950 | ~1.900 |
| Economía y posición regional | 1.587 (ficha 940 + comparador 647) | ~750 | ~1.100 |
| Brechas entre localidades | ~2.464 (análisis 1.103 + mitad b de censo ~700 + desigualdad 391 + territorial-adv 270) | ~650 | ~1.500 |
| Bienestar territorial | 5.696 | ~1.400 | ~1.400 |
| **Total** | **13.193** | **~3.750** | **~5.900** |

Ahorro: unas 7.300 palabras menos a la vista sumando pestañas (−55%) y unas 9.400 al abrir (−70%). Ninguna palabra
se borra: lo que sale de la vista queda en pestañas o en «Ver detalle». La mitad (b) de `censo` (~700) se estimó con el
texto estático de las líneas 9710-9777 más los rótulos que dibujan los gráficos.

---

## 3. Tabla de redirecciones

Mecanismo propuesto: el contenedor de cada vista absorbida conserva su `id` (deja de ser `<section>` de primer nivel
para que `PV` no lo cuente como vista). `PV.go` ya resuelve ids interiores (`viewOf`, línea ~40242), pero no abre
pestañas: hace falta un registro `window.__pvSub['censo' | 'ficha-comunal' | 'analisis-estrategico-censo']` con
`aplicar(sub)` (como el de `#matriz`) y un paso en `go()` que, si el destino está dentro de un panel de pestaña
oculto, active ese panel antes de desplazarse.

| `#id` antiguo | `#id` nuevo (pestaña o bloque) |
|---|---|
| `#censo` | `#censo` (vista «Población de Rengo», pestaña «Hoy · Censo 2024») |
| `#antes-despues` | `#censo/cambio` → panel `#antes-despues` (pestaña «Cambio 2017-2024») |
| `#proyeccion-poblacion` | `#censo/proyeccion` → panel `#proyeccion-poblacion` (pestaña «Hacia 2035») |
| `#ficha-comunal` | `#ficha-comunal` (pestaña «Economía y empleo») |
| `#comparador` | `#ficha-comunal/region` → panel `#comparador` (pestaña «Frente a la región») |
| `#analisis-estrategico-censo` | `#analisis-estrategico-censo` (pestaña «Resumen») |
| `#desigualdad` | `#analisis-estrategico-censo/inversion` → panel `#desigualdad` |
| `#territorial-adv` | `#analisis-estrategico-censo/ciudad-campo` → panel `#territorial-adv` |
| `#mbht-bienestar` | `#mbht-bienestar` (sin cambio) |
| `#censoVuln`, `#censoBrechas`, `#censoHeat`, `#censoMapa`, `#censoCompos` | mismos ids, dentro de `#analisis-estrategico-censo` (pestañas «Resumen», «Vulnerabilidad por índice» y «Top 15») |
| `#chartIdentity` | grupo D, o «Ver detalle» de `#analisis-estrategico-censo/inversion` |

Referencias que hay que actualizar además de los `href`: `sectionNames` (línea 28798), `navIco` (7319, 7329), lista de
secciones con `cat` (30566), mapas de palabras clave del asistente (31067 `sec:'antes-despues'`, 31251
`sec:'ficha-comunal'` y otras), `notasSeccion` (40887), `MOLDE_SECCIONES` (46729-46933, 47234), el `onclick`
`PV.go('analisis-estrategico-censo')` de la ficha metodológica de `censo` y los enlaces «Profundiza» de
`antes-despues` y `proyeccion-poblacion` (que pasarían a apuntar a pestañas de la misma vista).

---

## 4. Riesgos y dudas

### Cifras que no coinciden entre vistas

Las ya registradas en `window.discrepanciasDatos` se citan con su `id`; las demás son nuevas y habría que agregarlas.

| # | Tema | Valor A | Valor B | Estado |
|---|---|---|---|---|
| D1 | Población 2017 | 62.707 hab. (+1,5% a 2024) en `antes-despues` (`renderAntesDespues`, línea 26029) y en su molde (47238) | 58.825 hab. en `proyeccion-poblacion` (`PROY_CENSOS`, línea 29068) y en `mvv` (12299). La tasa 2017-2024 de 1,11% anual de `proyeccion-poblacion` es compatible con 58.825, no con 62.707 | **Nueva.** Es la más grave: al fusionar, las dos cifras quedan en pestañas vecinas de la misma vista |
| D2 | Índice de envejecimiento 2035 | 100 («1 mayor por joven», «alcanzará 100 en 2035») en el recuadro y la lectura de `censo` | 96,8 en `proyeccion-poblacion` (KPI y Gráfico 5) | **Nueva** |
| D3 | Año del primer dato del índice de envejecimiento | «2001 · 35» en el recuadro de `censo` | Su propia fuente dice «Censos 2002–2024»; `PROY_CENSOS` usa 2002 | **Nueva** |
| D4 | Número de localidades | «20 localidades» (encabezado de vulnerabilidad en `censo`); «24 localidades» (mapa de `censo` y `analisis-estrategico-censo`); «47 localidades» (ficha metodológica de `censo`) | «9 urbanas + 16 rurales» (25) y «42 localidades» (`#chartPobLocal`) en `territorial-adv` | **Nueva** |
| D5 | ICP de Rengo y Rosario | Rengo 0,195 y Rosario 0,182 (`CENSO_LOCALIDADES_GEO`, `censo`) | Rengo ciudad 0,186 y Rosario 0,215 en el texto de la Tabla 5 de `analisis-estrategico-censo` | Registrada: `icp-localidades-fuente` |
| D6 | IVFT urbano/rural | 0,107 / 0,126, factor 1,18 (`CENSO_BRECHA_UR`, línea 26450, `censo`) | 0,112 / 0,123, factor 1,10 (`ANEST_BRECHA`, línea 26780, `analisis-estrategico-censo`) | **Nueva** |
| D7 | Población urbana y rural de `territorial-adv` | 42.761 + 23.025 = 65.786 (`UV_DATA`, 25 registros) | 63.620 (Censo 2024); el subtítulo de `#chartPobLocal` dice «63.620 habitantes en 42 localidades», pero el gráfico dibuja 25 barras que suman 65.786 | Registrada en parte: `ciudad-campo-poblacion` y `poblacion-uv-data-no-censal`; el subtítulo es nuevo |
| D8 | Superficie comunal | 683,7 km² (`censo`) | 583 km² (`mbht-bienestar`) | Registrada: `superficie-comunal` |
| D9 | Manzanas censales | 826 (`censo`, `analisis-estrategico-censo`) | 665 (`mbht-bienestar`) | **Nueva** (pueden ser cortes distintos; el portal no lo explica) |
| D10 | Población por distrito | Los 11 distritos MBHT suman 58.570 (`DISTRITOS`, línea 13377), con el héroe diciendo 63.620 | Los 10 distritos de `PROY_DISTRITOS` (línea 29071) suman 55.918 en 2024 y 61.202 en 2035, frente a 63.620 y 69.631 comunales | **Nueva** |
| D11 | Distritos rurales que pierden población | «6 distritos rurales» (texto de Gráfico 7 y recomendación 2 de `proyeccion-poblacion`) | `PROY_DISTRITOS` tiene 7 con variación negativa (Cóbil, Apalta, Rosario Poniente, Esmeralda, Popeta, Chanqueahue, Lo de Lobo), dos de ellos rotulados «mixto» | **Nueva** |
| D12 | Lugar regional por número de empresas | «1° en Región O'Higgins» (puente de `ficha-comunal`) y «1° de la Región» (`comparador`) | «la coloca segunda en la región» (lectura de `ficha-comunal`) | **Nueva** |
| D13 | Año del registro de 4.439 empresas | «SII 2024» (`ficha-comunal`) | «SII · padrón 2023» (`comparador`) | **Nueva** |
| D14 | Escolaridad promedio | 10,4 años (`COMUNAS_COMP`, `comparador`, fuente SIEDU) | 11,8 años (`censo` y `antes-despues`, Censo 2024) | **Nueva** (fuentes distintas, no aclarado) |
| D15 | Migrantes | 2.796 (`censo`, `antes-despues`) | 3.245 (`etnografia`) | Registrada: `migrantes-2024` |
| D16 | Numeración de ejes | `ficha-comunal`: «Eje 1 · Cuidado y Bienestar», «Eje 2 · Desarrollo Económico Local» | `analisis-estrategico-censo`: «Eje 1 · Desarrollo Económico», «Eje 2 · Inclusión Digital», «Eje 3 · Cuidados & Adulto Mayor», «Eje 5 · Servicios Básicos & APR» (líneas 13812-13833); `proyeccion-poblacion` usa «Eje 3» para Cuidados y para Educación | Registrada en parte (`ejes-nomenclatura`); las líneas 13812-13833 no están en `docs/inventario-nombres-ejes.md` |
| D17 | Bibliografía | El texto dice «22 referencias» y `ANEST_BIBLIO` tiene 22 | `renderAnalisisEstrategico` dibuja `ANEST_BIBLIO.slice(0,21)`: la referencia 22 (Girardot, 2008) no se muestra | **Nueva** (es un dato que hoy ya no se ve) |
| D18 | Coma decimal | `desigualdad`: molde «0.718 … umbral 0.4» y tarjetas de `INEQ_DATA` con punto | Regla §3.6 | **Nueva** (formato, no cifra) |

**Cifras del Censo que sí coinciden** entre `censo`, `ficha-comunal`, `antes-despues`, `proyeccion-poblacion` y
`analisis-estrategico-censo`: 63.620 habitantes; 30.925 hombres y 32.695 mujeres (la pirámide suma exactamente eso);
25.124 viviendas (la dona de tipos suma 25.124); 22.338 hogares; 79,9% urbano (50.823) y 20,1% rural (12.797);
2.796 migrantes (las nacionalidades suman 2.796); 3.214 de pueblos originarios; 37 años de edad mediana; 19,7% de 60+
(12.523); 8.796 personas de 65+ (13,8%) e índice de envejecimiento 72,1 (8.796 / 12.203 × 100); servicios (agua 90,3,
alcantarillado 72,5, electricidad 99,7, internet 91,4); 11,8 años de escolaridad; 2,6% de analfabetismo; 5,3% de
hacinamiento; ICP 0,210, urbano 0,194, rural 0,269 (+38,7%) e IPSB 2,74×. La sobreestimación INE de 3,4% también
cuadra (65.786 / 63.620).

### Datos que podrían perderse al mover HTML

- **Gráficos en pestañas ocultas.** Chart.js y Leaflet dibujados dentro de un panel con `display:none` miden 0 px. Hoy
  `analisis-estrategico-censo` lo resuelve dibujando al cambiar de pestaña; las pestañas nuevas deben hacer lo mismo,
  y `#mapCensoVuln` necesita `invalidateSize()` al mostrarse.
- **Observadores por sección.** `renderFichaComunal` observa `#ficha-comunal` (línea 29410) e `initComparador` usa
  `lazyInitOnView('#comparador')` (línea 34426). Si `#comparador` queda en una pestaña oculta, el observador no se
  dispara nunca y la tabla queda vacía.
- **Tabla `POR_VISTA`** (línea 39993): las claves `censo`, `proyeccion-poblacion`, `desigualdad` y `territorial-adv`
  dejan de ser vistas. Hay que mover sus funciones a la clave de la vista anfitriona (las 4 de vulnerabilidad de
  `censo` pasan a `analisis-estrategico-censo`), respetando la regla del bloque: ninguna función en dos vistas.
- **Selector global de pestañas.** El manejador de `analisis-estrategico-censo` (línea 26924) usa
  `document.querySelectorAll('.anest-tab-btn')` y `.anest-tab-panel` sin acotar a la sección. Si las pestañas nuevas
  de `censo` o `ficha-comunal` reusan esas clases, un clic en una vista cambiaría paneles de la otra.
  `proyeccion-poblacion` ya reusa `.anest-block-sub` para estilos.
- **Choque de nombres.** `#comparadorGrid` (antes-despues) y `#compGrid` (comparador) viven juntos si ambos terminan
  cerca; además existe `renderComparador()` (línea 24840), que no tiene relación con esta vista (dibuja metas en
  `#chartComparador`). Al mover, no confundirlas.
- **Recomendaciones duplicadas.** Cuidados, conectividad rural y observatorio de datos aparecen en tres vistas
  (`analisis-estrategico-censo`, `proyeccion-poblacion`, `mbht-bienestar`). Se pueden plegar, no fusionar: cada una
  cita cifras de su propio estudio.
- **Indicadores del plan dentro de `desigualdad`.** «Concentración Eje 1+4», «Acciones NNA», «Dependencia FNDR» y
  «Pipeline programas» no son brechas entre localidades. Se mantienen en la pestaña, pero el grupo A o F podría
  reclamarlos.

### Decisiones que necesitan al municipio

1. Población oficial 2017 (D1) y cuál serie usa el capítulo de población.
2. Índice de envejecimiento 2035: 100 o 96,8 (D2).
3. Unidad territorial oficial para «localidades» (D4) y correspondencia con distritos (D10).
4. Si la ficha económica debe decir «primera» o «segunda» en la región (D12) y el año del registro SII (D13).
5. Qué estructura de índices (CENSO_* o ANEST_*) es la validada, para poder dejar una sola copia de ranking, heatmap y
   brechas (D5, D6).
6. Si «Identidad local percibida» pasa al grupo D.

---

## 5. Esfuerzo de implementación y funciones JS

| Vista resultante | Esfuerzo | Por qué |
|---|---|---|
| Población de Rengo | **Alto** | 3 vistas de 3 capítulos (II, III, IX), 19 funciones de dibujo (9 de censo, 9 de proyección y `renderAntesDespues`), pestañas nuevas con registro `__pvSub` |
| Economía y posición regional | **Medio** | 2 vistas del mismo capítulo; hay que cambiar el arranque perezoso del comparador |
| Brechas entre localidades | **Alto** | mover el mapa Leaflet, 4 gráficos y la ficha metodológica de `censo`, sumar 2 pestañas y acotar el manejador de pestañas |
| Bienestar territorial | **Bajo** | solo agregar 3 selectores a `window.CAPAS_DETALLE` |

Funciones y datos de los que depende cada vista actual:

- **`censo`:** en `POR_VISTA['censo']`: `renderCensoKPI`, `renderCensoUR`, `renderCensoPiramide`, `renderCensoEtario`,
  `renderCensoMigra`, `renderCensoViv`, `renderCensoVivKPI`, `renderCensoSvc`, `renderCensoEduEmp`,
  `renderCensoVulnRanking`, `renderCensoBrechaUR`, `renderCensoHeatmap`, `renderCensoComposicion` (líneas 26484-26733).
  Mapa: `renderCensoMapaVuln` (26657), arrancado por «ARRANQUE DE LOS MAPAS» (`declarar('mapCensoVuln', …)`, 48154).
  Datos: `CENSO_2024`, `CENSO_PIRAMIDE`, `CENSO_NACIONALIDADES`, `CENSO_VIVIENDA` (26424-26427), `CENSO_BRECHA_UR`
  (26450), `CENSO_LOCALIDADES_GEO`. Metadatos que buscan sus ids: `metadataIndicadores` (42437-42440), ficha
  `.map-meta` de `#mapCensoVuln` (43037), notas de mapa (49197, 49402), `FIT` y `CON_LOCALIDADES` (49080, 49374), CSS
  `#mapCensoVuln` (49072, 49075).
- **`ficha-comunal`:** `renderFichaComunal` (29363) con `IntersectionObserver` sobre `#ficha-comunal` (29410),
  `FICHA_CHARTS`; lienzos `fichaChartSexo`, `fichaChartLaboral`, `fichaChartEmpresas`, `fichaChartVacantes`,
  `fichaChartInversion`.
- **`comparador`:** `initComparador` (33457) vía `lazyInitOnView('#comparador')` (34426) → `renderComparadorGrid`,
  `renderComparadorTable`, `renderComparadorInsight` (33379-33441); datos `COMUNAS_COMP`, `COMP_METRICS`,
  `_compSel`; usa `showToast`.
- **`antes-despues`:** `renderAntesDespues` (26025), llamada al arrancar (28948) sobre `#comparadorGrid`.
- **`proyeccion-poblacion`:** `renderProyTrayectoria`, `renderProyMetodos`, `renderProyEtaria`,
  `renderProyDependencia`, `renderProyEnvejecimiento`, `renderProyHistorica`, `renderProyVarDistrital`,
  `renderProyIEDistrital`, `renderProyEvolucionEtaria` (y `renderProyAll`), con banderas `_proyDone`; datos `PROY_*`
  (28966-29088).
- **`analisis-estrategico-censo`:** `renderAnalisisEstrategico` (26849), que también arma las pestañas (26924) y llama
  a `renderAnestChartsResultados`, `renderAnestChartScatter`, `renderAnestChartCompos`, `renderAnestHeatmap`,
  `renderAnestChartBubble` al cambiar de pestaña; datos `ANEST_METODO`, `ANEST_STATS`, `ANEST_QUINTILES`,
  `ANEST_BRECHA`, `ANEST_INDICES`, `ANEST_TOP15`, `ANEST_PERFILES`, `ANEST_RECOM`, `ANEST_BIBLIO` (26739-26848).
- **`desigualdad`:** `renderInequality` (22918), `renderBIPSector` (22927), `renderIdentityChart` (22935); datos
  `INEQ_DATA`, `BIP_SECTORS`.
- **`territorial-adv`:** `renderURCompare`, `renderScatter`, `renderInvCap`, `renderBipDens`, `renderPobLocal`
  (23700-23745); datos `UV_DATA` (22376), compartidos con vistas del grupo C (`mapa`, `territorio`, `comparador-uv`,
  `calculadora-uv`): no mover ni duplicar el arreglo.
- **`mbht-bienestar`:** función autoejecutable al final de la sección (13298-13550): `_init` con
  `IntersectionObserver` sobre `#mbht-bienestar`, `_renderRadar`, `_renderQuintiles`, `_renderMBHTMap`, leyenda
  `_mbhtLeyendaHTML`; datos `DISTRITOS` publicados como `window.MBHT_DISTRITOS` (los lee la ficha `.map-meta`,
  48473); arranque en `window.__mapasPortal['mbhtMap']`. Capas en `window.CAPAS_DETALLE`.

Orden sugerido al implementar: primero `mbht-bienestar` (bajo riesgo), luego Economía, luego Población y al final
Brechas (depende de mover la mitad b de `censo`). En cada paso, revisar 375 y 1440 px, que cada `#id` antiguo abra su
pestaña y que no quede ningún lienzo en blanco.
