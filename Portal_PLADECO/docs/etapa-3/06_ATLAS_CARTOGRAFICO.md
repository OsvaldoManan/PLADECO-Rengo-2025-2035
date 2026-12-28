# Atlas cartográfico

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Son 58 mapas en nueve temas. Se exportan con las mismas funciones que arman la maqueta 3D, así que cada zona, color y cifra es igual en 2D y en 3D.

- `inteligencia/capas.py` exporta las capas a `inteligencia/capas/`.
- `inteligencia/atlas.py` arma el catálogo `inteligencia/atlas.json`.
- `inteligencia/mapas.js` tiene la galería, el visor, el comparador, el tiempo y los recorridos.

Además, los indicadores con datos suficientes se pueden ver como mapa por unidad vecinal o por localidad. Si no hay al menos nueve territorios con dato, el mapa no se ofrece.

## Inventario

| Clave | Mapa | Fuente | Fecha | Cobertura | Tipo |
|---|---|---|---|---|---|
| `mayores` | Personas de 60 años o más | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia. | 2024 | Comuna | Zonas |
| `ninez` | Niñas y niños de 0 a 13 años | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia. | 2024 | Comuna | Zonas |
| `escolaridad` | Años de estudio | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). | 2024 | Comuna | Zonas |
| `internet` | Hogares con internet | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia. | 2024 | Comuna | Zonas |
| `agua_red` | Viviendas con agua de la red pública | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia. | 2024 | Comuna | Zonas |
| `hacinamiento` | Viviendas hacinadas | INE, Censo de Población y Vivienda 2024, base por manzana y entidad (CC BY-SA 4.0). Porcentajes de elaboración propia. | 2024 | Comuna | Zonas |
| `mayores_calor` | Personas mayores y calor | Cálculo propio con INE, Censo 2024 (CC BY-SA 4.0), y USGS y NASA, Landsat 8 y 9 (dominio público): mediana de 18 imágenes de enero y febrero de 2022, 2023, 2025 y 2026. | 2022 a 2026 | Comuna | Zonas |
| `deficit` | Viviendas que faltan, 2024 | Ministerio de Vivienda y Urbanismo, déficit habitacional cuantitativo 2024, con datos del Censo 2024 del INE. | 2024 | Comuna | Zonas |
| `vivienda_social` | Vivienda social y proyectos con subsidio | Ministerio de Vivienda y Urbanismo, Catastro Nacional de Viviendas Sociales y registros de subsidios DS19 y DS49. | Sin fecha declarada | Comuna | Zonas |
| `barrios` | Barrios del programa Quiero Mi Barrio | Ministerio de Vivienda y Urbanismo, Programa de Recuperación de Barrios. | 2006 a 2019 | Barrios del programa | Zonas |
| `unidades_vecinales` | Unidades vecinales | Ministerio de Desarrollo Social y Familia, unidades vecinales, servidas por el Ministerio de Vivienda y Urbanismo. | Sin fecha declarada | Comuna | Zonas |
| `areas_verdes` | Plazas y áreas verdes | Ministerio de Vivienda y Urbanismo, SEREMI, catastro de áreas verdes, cargado en 2020. | 2020 | Zonas urbanas | Zonas |
| `salud` | Red de salud y emergencia | Ministerio de Salud, establecimientos vigentes a junio de 2026, cuarteles de Bomberos y bases SAMU. | 2026 | Comuna | Puntos |
| `hospital` | Tiempo al hospital más cercano | Ministerio de Salud, análisis de distancia a hospitales, 2025. | 2025 | Comuna | Puntos |
| `farmacias` | Farmacias | Ministerio de Salud, Farmanet, y © OpenStreetMap contributors (ODbL). | 2026 | Comuna | Puntos |
| `jardines` | Jardines infantiles y salas cuna | Ministerio de Educación, Centro de Estudios: matrícula 2025 y ubicación 2021. | 2021 y 2025 | Comuna | Puntos |
| `agua_potable` | Quién entrega el agua potable | Dirección de Obras Hidráulicas, MOP (actualización indicada: 30-06-2026), y Superintendencia de Servicios Sanitarios. | 2026 | Comuna | Zonas |
| `reciclaje` | Puntos de reciclaje | Ministerio del Medio Ambiente, Puntos Limpios. Consultado el 26-12-2026. | 2026 | Comuna | Puntos |
| `caminos` | Caminos según su superficie | Dirección de Vialidad, MOP. Consultado el 26-12-2026. | 2026 | Caminos públicos | Líneas |
| `pavimento` | Estado del pavimento, 2019 | Dirección de Vialidad, MOP, auscultación automatizada de pavimentos. | 2019 | Caminos públicos | Líneas |
| `transito` | Puentes y vehículos por día | Dirección de Vialidad, MOP: puentes y Plan Nacional de Censos 2025. | 2025 | Caminos públicos | Puntos |
| `transporte` | Paraderos y estaciones | © OpenStreetMap contributors (ODbL), 26-12-2026. | 2026 | Comuna | Puntos |
| `ciclovias` | Ciclovías | © OpenStreetMap contributors (ODbL) y Ministerio de Obras Públicas, abril de 2025. | 2025 y 2026 | Comuna | Líneas |
| `bencineras` | Bencineras | © OpenStreetMap contributors (ODbL), contrastado con la Comisión Nacional de Energía. | 2026 | Comuna | Puntos |
| `siniestros` | Accidentes con personas heridas, por año | CONASET y Carabineros de Chile, 2020-2024. | 2020 a 2024 | Comuna | Puntos |
| `puntos_criticos` | Puntos críticos de invierno, 2026 | Capa «Puntos críticos, invierno 2026» publicada por el Ministerio de Salud, julio de 2026. No indica qué organismo la elaboró. | 2026 | Comuna | Puntos |
| `aguas_lluvias` | Sumideros y aguas lluvias | Ministerio de Vivienda y Urbanismo, catastro de aguas lluvias de O'Higgins, capa «Rengo», actualizada en septiembre de 2026. | 2026 | Zonas urbanas | Puntos |
| `inundacion_2023` | Zonas que se inundaron en 2023 | Capa «Áreas de inundación 2023» publicada por el Ministerio de Salud, actualizada en 2024. | 2023 | Comuna | Zonas |
| `quemas` | Áreas quemadas, 2000 a 2026 | NASA, MODIS MCD64A1 v6.1 (datos abiertos), febrero de 2000 a octubre de 2026. | 2000 a 2026 | Comuna | Imagen de satélite |
| `sismos` | Sismos bajo la comuna | Servicio Geológico de Estados Unidos (USGS), catálogo ComCat. | 1972 a 2025 | Más allá de la comuna | Puntos |
| `fallas` | Fallas geológicas en estudio | Maldonado y otros (2021), Scientific Data 8:20; Melnick, Maldonado y Contreras (2020), PANGAEA (CC BY 4.0). | 2020 y 2021 | Comuna | Líneas |
| `obras_mop` | Obras y emergencias del MOP | Ministerio de Obras Públicas, contratos de obra y emergencias en infraestructura. Consultado el 27-12-2026. | 2026 | Comuna | Puntos |
| `canales` | Canales de riego | Comisión Nacional de Riego, 2020. Servido por la Superintendencia del Medio Ambiente. | 2020 | Comuna | Líneas |
| `bocatomas` | Bocatomas de los canales | Comisión Nacional de Riego, bocatomas, servidas por el Ministerio de Obras Públicas, 2022. | 2022 | Comuna | Puntos |
| `estaciones` | Embalses y estaciones de agua | Dirección General de Aguas (red hidrométrica) y Dirección de Obras Hidráulicas, MOP. | 2022 y 2023 | Más allá de la comuna | Puntos |
| `subcuencas` | Hacia dónde corre el agua | Dirección General de Aguas, Banco Nacional de Aguas. Servido por la Superintendencia del Medio Ambiente. | Sin fecha declarada | Comuna | Zonas |
| `aguas` | Límites a nuevos derechos de agua | Dirección General de Aguas, actualización de julio de 2026. | 2026 | Comuna | Zonas |
| `humedales` | Humedales | Ministerio del Medio Ambiente, inventario de humedales, 2024. Servido por la Superintendencia del Medio Ambiente. | 2024 | Comuna | Zonas |
| `glaciares` | Glaciares | Dirección General de Aguas, Inventario Público de Glaciares 2022. | 2022 | Más allá de la comuna | Zonas |
| `cobertura` | Qué cubre el suelo | ESA WorldCover 2021 (CC BY 4.0). Contiene datos modificados de Copernicus Sentinel 2021. | 2021 | Comuna | Imagen de satélite |
| `pendiente` | Qué tan inclinado es el terreno | Cálculo propio con Copernicus DEM GLO-30. © DLR e.V. 2010-2014 y © Airbus Defence and Space GmbH 2014-2018, provisto por la Unión Europea y la ESA. | 2011 a 2015 | Comuna | Imagen de satélite |
| `biodiversidad` | Sitios prioritarios de biodiversidad | Ministerio del Medio Ambiente, 2020. Servido por la Superintendencia del Medio Ambiente. | 2020 | Comuna | Zonas |
| `ecosistemas` | Vegetación natural de cada zona | Ministerio del Medio Ambiente, pisos vegetacionales de Luebert y Pliscoff. Servido por la Superintendencia del Medio Ambiente. | 2017 | Comuna | Zonas |
| `calor` | Calor del suelo en verano | USGS y NASA, Landsat 8 y 9 (dominio público): mediana de 18 imágenes de enero y febrero de 2022, 2023, 2025 y 2026. | 2022 a 2026 | Comuna | Imagen de satélite |
| `aire` | Calidad del aire | Ministerio del Medio Ambiente, SINCA, estación Rengo. Datos de 2017 a 2025. | 2017 a 2025 | Estación Rengo | Puntos |
| `otono` | Otoño: viñas y huertos en color | Contiene datos modificados de Copernicus Sentinel 2025 y 2026 (Sentinel-2). | mayo de 2026 | Comuna | Imagen de satélite |
| `invierno` | Invierno: cordillera con nieve | Contiene datos modificados de Copernicus Sentinel 2025 y 2026 (Sentinel-2). | agosto de 2025 | Comuna | Imagen de satélite |
| `primavera` | Primavera: deshielo | Contiene datos modificados de Copernicus Sentinel 2025 y 2026 (Sentinel-2). | octubre de 2025 | Comuna | Imagen de satélite |
| `atractivos` | Atractivos turísticos | Servicio Nacional de Turismo, atractivos turísticos, servidos por el Ministerio de Obras Públicas en 2025. | 2025 | Comuna | Puntos |
| `mineria` | Faenas mineras | Servicio Nacional de Geología y Minería, instalaciones mineras, noviembre de 2025. | 2025 | Comuna | Puntos |
| `electrica` | Líneas de alta tensión | Ministerio de Energía, servido por la Superintendencia del Medio Ambiente, y © OpenStreetMap contributors (ODbL). | 2018 a 2026 | Comuna | Líneas |
| `solares` | Parques solares | Contorno: © OpenStreetMap contributors (ODbL). Potencia: Ministerio de Energía, 2024-2025. | 2024 a 2026 | Comuna | Zonas |
| `ambiental` | Proyectos con evaluación ambiental | Superintendencia del Medio Ambiente, registro de resoluciones de calificación ambiental. | hasta 2015 | Comuna | Puntos |
| `limite_urbano` | Límite urbano consolidado, 1993 a 2022 | Ministerio de Vivienda y Urbanismo, crecimiento urbano, mediciones de 1993, 2002, 2006, 2011, 2017 y 2022. | 1993 a 2022 | Zonas urbanas | Zonas |
| `crecimiento` | Crecimiento de la ciudad, 1985 a 2015 | Centro Aeroespacial Alemán (DLR), World Settlement Footprint Evolution (CC BY 4.0). | 1985 a 2015 | Comuna | Imagen de satélite |
| `edificios_nuevos` | Edificios nuevos, 2016 a 2023 | Google Research, Open Buildings 2.5D Temporal (CC BY 4.0). | 2016 a 2023 | Comuna | Imagen de satélite |
| `arboles` | Pérdida de árboles, 2001 a 2025 | Universidad de Maryland, Global Forest Change v1.13, Hansen y otros (CC BY 4.0). | 2001 a 2025 | Comuna | Imagen de satélite |
| `luces` | Luces de noche, 2014 y 2024 | Earth Observation Group, compuestos VIIRS, publicados por el Banco Mundial y la Universidad de Michigan, Light Every Night (abiertos con atribución, ODbL y CC BY 4.0). | 2014 y 2024 | Comuna | Imagen de satélite |

## A través del tiempo

Ocho temas: crecimiento de la ciudad, límite urbano, edificios nuevos, pérdida de árboles, luces de noche, accidentes con personas heridas, proyectos de inversión y población en los censos. Solo se muestran años observados. No se interpola.

## Recorridos

| Recorrido | Paradas |
|---|---|
| Conoce Rengo en tres minutos | 5 |
| Las brechas territoriales de Rengo | 6 |
| Cómo ha crecido la comuna | 6 |
| Seguridad y emergencias | 5 |
| El futuro de Rengo hacia 2035 | 5 |
| Patrimonio y turismo | 4 |
| Cambio climático | 6 |
| El agua y el territorio | 6 |
| La movilidad de las localidades rurales | 5 |
| Las inversiones de la comuna | 4 |
| El envejecimiento de la población | 4 |
| La estrategia energética de Rengo | 4 |

## Límites

- Los fondos de calles y satélite son de terceros y necesitan conexión. No se guardan en el equipo.
- El visor ocupa hasta 1360 px, no los 1600 px que sugiere el encargo. Para más espacio está la pantalla completa.
- La descarga en GeoJSON está en los mapas con zonas, líneas o puntos, no en las imágenes de satélite.
