# Inventario de nombres y colores de los 6 ejes (C1, v45.378)

Rama `mejora-visual`, 08-12-2026. **No se cambió ningún nombre ni color.** Este documento reúne las variantes
que usa el portal para que SECPLAC fije la lista oficial. Cuando exista, se carga en `window.EJES_OFICIALES`
(`index.html`, bloque «EJES OFICIALES · PENDIENTE SECPLAC») y recién entonces se unifican los textos.

Discrepancia registrada: `ejes-nomenclatura` en `window.discrepanciasDatos` (tabla visible al final de Metodología).
Números de línea de `Portal_PLADECO/index.html` en esta versión.

## 1. Nombres por eje

| Eje | Variante | Dónde (línea) |
|---|---|---|
| 1 | Cuidado y Bienestar | Resumen y tarjetas (9445, 10412), Matriz palancas (15431) |
| 1 | Cultura, Turismo, Deporte y Bienestar Social | Cascada ERD (16510), respuesta del asistente «Los 6 ejes son» (41768), README del sistema de diseño |
| 1 | Desarrollo Social y Comunitario | Matriz estratégica (15570, 15744, 16215) y listas de ámbitos (18823, 19158, 40769) |
| 1 | Desarrollo Comunitario · Salud y Bienestar Social · Deportes, Turismo y Cultura | Comisiones del Concejo (22321–22323) |
| 1 | Social y Salud | POA y encuesta (23012, 24561, 24768, 31949) |
| 1 | Social | Mapa de calor ODS (23662) |
| 1 | Desarrollo Social y Salud | Diagrama Sankey (34842) |
| 2 | Desarrollo Económico Local | Resumen (9453), Sankey (34843) |
| 2 | Fomento Productivo | Resumen (9461) |
| 2 | Desarrollo Económico Comunal | Comisiones (22324), README del sistema de diseño |
| 2 | Desarrollo Económico | Asistente (41768), cascada ERD (16511) |
| 2 | Económico | POA, encuesta, mapa ODS (23012, 23662) |
| 3 | Educación | Asistente (41768), POA (23012), mapa ODS (23662), tabla de ámbitos (43526) |
| 3 | Educación y Capital Humano | Cascada ERD (16512) |
| 3 | Educación y Capacitación | Comisiones (22325) |
| 3 | Educación y Capacitación para el Desarrollo Humano | README del sistema de diseño |
| 3 | Educación, Cultura y Deporte | Sankey (34844) |
| 3 | Cuidados y Bienestar | 13862, 13878 (mismo nombre que el Eje 1 en 9445) |
| 4 | Territorio | Cascada ERD (16513) |
| 4 | Ordenamiento Territorial y Medio Ambiente / y MA | Matriz (15596, 15887, 16237) |
| 4 | Ordenamiento territorial | Tabla de ámbitos (43511, 43516) |
| 4 | Desarrollo Urbano e Infraestructura | Comisiones (22326) |
| 4 | Desarrollo Urbano, Vivienda, Vialidad y Medio Ambiente | README del sistema de diseño |
| 4 | Urbano y M.A. · Urbano/MA · Urbano y Medio Ambiente | POA (23012), mapa ODS (23662), asistente (41768) |
| 4 | Territorio y M.A. | Sankey (34845) |
| 4 | Vivienda y Barrios | Voz NNA (27148) |
| 5 | Seguridad Pública y Emergencias | Comisiones (22327) |
| 5 | Seguridad Pública y Gestión de Riesgos | README del sistema de diseño |
| 5 | Seguridad Ciudadana | Sankey (34846) |
| 5 | Seguridad | POA, mapa ODS, asistente (23012, 23662, 41768) |
| 5 | Medio Ambiente y Sustentabilidad | Cascada ERD (16514) |
| 5 | Medio Ambiente | Voz NNA (27149) |
| 5 | Desarrollo Rural Territorial | 11146 |
| 6 | Gestión Estratégica | Resumen (9477), 42518 |
| 6 | Gestión Municipal Moderna | 10379, cascada ERD (16515) |
| 6 | Innovación y Gestión Municipal | Comisiones (22320) |
| 6 | Innovación y Modernización de la Gestión Municipal | README del sistema de diseño |
| 6 | Gestión Municipal / Gestión municipal / Gestión | POA, Sankey, tabla de ámbitos, mapa ODS (23012, 34847, 43521, 23662) |

## 2. Colores por eje

Conviven dos paletas. Ninguna es oficial.

| Eje | Paleta A (variables `--eje1…6`, línea 383) | Paleta B (objetos de datos `eje:N,color:…`, desde línea 22550) |
|---|---|---|
| 1 | #c0392b | #e63946 |
| 2 | #f5921d | #f4a261 |
| 3 | #2d9a4d | #2a9d8f |
| 4 | #1F3864 | #3d68ae |
| 5 | #8B1A1A | #d62828 |
| 6 | #2980b9 | #457b9d |

## 3. Conflictos que no son solo de redacción

1. **Eje 5:** se llama «Seguridad» en unas vistas y «Medio Ambiente» o «Desarrollo Rural Territorial» en otras.
   El Medio Ambiente aparece también dentro del Eje 4.
2. **Eje 3:** se llama «Educación» en la mayoría de las vistas, pero «Cuidados y Bienestar» en 13862 y 13878,
   que es casi el nombre que el resumen da al Eje 1.
3. **Eje 1:** la cascada ERD y el asistente le asignan Cultura, Turismo y Deporte. El Sankey pone Cultura y
   Deporte en el Eje 3.
4. El propio portal ya anota en 44919 un caso de «Eje 1 · Desarrollo Económico» usado para el Eje 2.

## 4. Lo que necesita SECPLAC

La lista oficial de los 6 ejes: número, nombre largo, nombre corto para gráficos y color. Con ella se completa
`window.EJES_OFICIALES` y se reemplazan las variantes de este inventario en una sola pasada.
