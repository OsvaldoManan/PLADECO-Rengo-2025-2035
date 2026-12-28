# Gobernanza de datos

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

## Reglas

1. Un dato ausente queda vacío. Nunca se guarda como cero.
2. Cada indicador lleva unidad, fuente, fecha, método y tipo.
3. Un dato que el INE reserva no se descuenta en silencio: se usa el total oficial o no se muestra.
4. Si la fuente cubre solo una parte de la comuna, fuera de ella no hay dato.
5. Un censo antiguo no se marca como desactualizado si es el último.

`#calidad-datos` muestra estas etiquetas en 120 fichas. `#para-investigar` entrega citas en APA 7, BibTeX y RIS, el diccionario y las descargas.

## Indicadores por territorio

| Clave | Indicador | Unidad | Fuente | Fecha | Tipo |
|---|---|---|---|---|---|
| `per` | Población | personas | INE, Censo de Población y Vivienda 2024 | 2024 | Dato oficial |
| `hog` | Hogares | hogares | INE, Censo de Población y Vivienda 2024 | 2024 | Dato oficial |
| `viv` | Viviendas | viviendas | INE, Censo de Población y Vivienda 2024 | 2024 | Dato oficial |
| `km2` | Superficie | km² | Ministerio de Desarrollo Social y Familia | sin fecha declarada | Cálculo propio con datos oficiales |
| `dens` | Densidad | personas por km² | INE, Censo de Población y Vivienda 2024, y límite del Ministerio de Desarrollo Social | 2024 | Cálculo propio con datos oficiales |
| `n013` | Niñas y niños de 0 a 13 años | personas | INE, Censo de Población y Vivienda 2024 | 2024 | Dato oficial |
| `n60` | Personas de 60 años o más | personas | INE, Censo de Población y Vivienda 2024 | 2024 | Dato oficial |
| `p013` | Niñas y niños de 0 a 13 años | % de la población | INE, Censo de Población y Vivienda 2024 | 2024 | Cálculo propio con datos oficiales |
| `p60` | Personas de 60 años o más | % de la población | INE, Censo de Población y Vivienda 2024 | 2024 | Cálculo propio con datos oficiales |
| `pmig` | Personas nacidas en otro país | % de la población | INE, Censo de Población y Vivienda 2024 | 2024 | Cálculo propio con datos oficiales |
| `icp` | Índice compuesto de vulnerabilidad | de 0 a 1, más alto es más vulnerable | PLADECO, estudio de vulnerabilidad con datos del Censo 2024 | 2024 | Cálculo propio con datos oficiales |
| `bht` | Bienestar humano territorial | de 0 a 1, más alto es mejor | Centro de Inteligencia Territorial, Universidad Adolfo Ibáñez | planillas sin fecha registrada | Cálculo propio con datos oficiales |
| `phac` | Viviendas hacinadas | % de las viviendas ocupadas | INE, Censo de Población y Vivienda 2024 | 2024 | Cálculo propio con datos oficiales |
| `pagua` | Viviendas con agua de la red pública | % de las viviendas ocupadas | INE, Censo de Población y Vivienda 2024 | 2024 | Cálculo propio con datos oficiales |
| `def` | Viviendas que faltan | viviendas | Ministerio de Vivienda y Urbanismo, déficit habitacional cuantitativo | 2024 | Dato oficial |
| `esc` | Años de estudio | años promedio, 18 años o más | INE, Censo de Población y Vivienda 2024 | 2024 | Cálculo propio con datos oficiales |
| `pint` | Viviendas con internet | % de las viviendas ocupadas | INE, Censo de Población y Vivienda 2024 | 2024 | Cálculo propio con datos oficiales |
| `nedu` | Establecimientos educacionales | establecimientos | Ministerio de Educación, Directorio Oficial 2026 | 2026 | Cálculo propio con datos oficiales |
| `mat` | Matrícula | estudiantes | Ministerio de Educación | 30 de abril de 2026 | Cálculo propio con datos oficiales |
| `njar` | Jardines infantiles | jardines | Ministerio de Educación | matrícula 2025, ubicación 2021 | Cálculo propio con datos oficiales |
| `nsal` | Establecimientos públicos de salud | establecimientos | Ministerio de Salud | junio de 2026 | Cálculo propio con datos oficiales |
| `dsal` | Distancia al centro público de salud más cercano | metros en línea recta, promedio por persona | INE, Censo de Población y Vivienda 2024 y Ministerio de Salud | 2024 y 2026 | Cálculo propio con datos oficiales |
| `p60lejos` | Personas mayores a más de 1,5 km de un centro público de salud | % de las personas de 60 años o más | INE, Censo de Población y Vivienda 2024 y Ministerio de Salud | 2024 y 2026 | Cálculo propio con datos oficiales |
| `thos` | Tiempo al hospital más cercano | minutos | Ministerio de Salud | 2025 | Cálculo propio con datos oficiales |
| `nfar` | Farmacias | farmacias | Ministerio de Salud y OpenStreetMap | diciembre de 2026 | Cálculo propio con datos oficiales |
| `neme` | Cuarteles de bomberos y SAMU | recintos | Ministerio de Salud | 2023 a 2026 | Cálculo propio con datos oficiales |
| `nsin` | Accidentes de tránsito | accidentes entre 2020 y 2024 | CONASET y Carabineros de Chile | 2020 a 2024 | Cálculo propio con datos oficiales |
| `nsinh` | Accidentes con personas heridas o fallecidas | accidentes entre 2020 y 2024 | CONASET y Carabineros de Chile | 2020 a 2024 | Cálculo propio con datos oficiales |
| `npar` | Paraderos y estaciones | puntos | OpenStreetMap | diciembre de 2026 | Cálculo propio con datos oficiales |
| `ppar` | Personas a 800 m o menos de un paradero | % de la población | INE, Censo de Población y Vivienda 2024 y OpenStreetMap | 2024 y 2026 | Cálculo propio con datos oficiales |
| `temp` | Temperatura del suelo en verano | °C, promedio por persona | USGS y NASA, Landsat 8 y 9 | veranos de 2022, 2023, 2025 y 2026 | Estimación |
| `veg` | Suelo con vegetación o cultivos | % de la superficie | Agencia Espacial Europea, WorldCover | 2021 | Estimación |
| `pries` | Personas en zonas de riesgo del plan intercomunal | % de la población | Ministerio de Vivienda y Urbanismo, Plan Regulador Intercomunal Río Claro | instrumento vigente | Cálculo propio con datos oficiales |
| `npc` | Puntos críticos de invierno | puntos | Capa publicada por el Ministerio de Salud | julio de 2026 | Cálculo propio con datos oficiales |
| `nrec` | Puntos de reciclaje | puntos | Ministerio del Medio Ambiente | diciembre de 2026 | Cálculo propio con datos oficiales |
| `nesp` | Espacios públicos catastrados | espacios | SECPLAC, catastro de espacios públicos | abril de 2026 | Registro municipal |
| `espm` | Espacios públicos en estado deficiente o crítico | espacios | SECPLAC, catastro de espacios públicos | abril de 2026 | Registro municipal |
| `nver` | Plazas y áreas verdes | áreas | Ministerio de Vivienda y Urbanismo | cargado en 2020 | Cálculo propio con datos oficiales |
| `m2ver` | Áreas verdes por habitante urbano | m² por habitante de zona urbana | Ministerio de Vivienda y Urbanismo, y INE, Censo de Población y Vivienda 2024 | 2020 y 2024 | Cálculo propio con datos oficiales |
| `pver` | Personas de zona urbana a 500 m o menos de un área verde | % de la población urbana | Ministerio de Vivienda y Urbanismo, y INE, Censo de Población y Vivienda 2024 | 2020 y 2024 | Cálculo propio con datos oficiales |
| `ninv` | Proyectos históricos asociados | proyectos | Banco Integrado de Proyectos | 1997 a 2026 | Cálculo propio con datos oficiales |
| `inv` | Costo registrado de esos proyectos | miles de pesos de cada año | Banco Integrado de Proyectos | 1997 a 2026 | Cálculo propio con datos oficiales |
| `edn` | Superficie edificada que apareció entre 2016 y 2023 | % de lo edificado en 2023 | Google Research, Open Buildings | 2016 a 2023 | Estimación |

## Diferencias que la municipalidad debe resolver

- **Superficie comunal.** El portal usa 592 km², la cifra de la matriz. La Biblioteca del Congreso informa 755,0 km² en su Reporte Comunal 2026 y otra tabla del portal dice 683,7 km². La portada lo explica y da la densidad como un rango.
- **Escolaridad.** 11,8 y 11,1 años, según la fuente.
- **Personas nacidas en otro país.** El plan dice 4,4 % y el Censo 2024 da 5,1 %.

El catálogo de fuentes está en [registros/fuentes.csv](registros/fuentes.csv).
