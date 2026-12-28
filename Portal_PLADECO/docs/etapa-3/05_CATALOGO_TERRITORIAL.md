# Catálogo territorial

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Son 21 unidades vecinales y 40 localidades del Censo. Sirven para cosas distintas y no se deben sumar entre sí.

- **Localidad del Censo.** La define el INE para contar personas. No tiene un límite publicado: el portal suma sus manzanas y entidades, y cuenta los puntos a 2 km o menos del centro de su población.
- **Unidad vecinal.** Es la división municipal. El portal usa el límite que publica el Ministerio de Desarrollo Social y los nombres del diagnóstico de 2026. La municipalidad debe confirmarlos.

Por eso Rosario tiene 4.696 personas como localidad y 5.168 como unidad vecinal.

El catálogo vive en `nucleo/territorios.js`, que genera `nucleo/territorios.py`.

## Unidades vecinales

| Identificador | Nombre | Área | Población 2024 | Hogares | Aviso por poca población |
|---|---|---|---|---|---|
| `uv-u01` | Valle del Claro Sur (UV 1 urbana) | Urbano | 7.722 | 2.848 |  |
| `uv-u02` | Villa Deseada (UV 2 urbana) | Urbano | 3.932 | 1.382 |  |
| `uv-u03` | Arturo Prat (UV 3 urbana) | Urbano | 5.111 | 1.814 |  |
| `uv-u04` | La Isla (UV 4 urbana) | Urbano | 7.641 | 2.613 |  |
| `uv-u05` | Juan Egenau (UV 5 urbana) | Urbano | 3.922 | 1.497 |  |
| `uv-u06` | La Central (UV 6 urbana) | Urbano | 897 | 286 |  |
| `uv-u07` | Carlos Condell (UV 7 urbana) | Urbano | 6.157 | 2.051 |  |
| `uv-u08` | Capitán Benigno Román (UV 8 urbana) | Urbano | 3.180 | 1.167 |  |
| `uv-u09` | Rosario (Manuel Francisco Correa) (UV 9 urbana) | Urbano | 5.168 | 1.816 |  |
| `uv-r01` | Villa del Cóbil (UV 1 rural) | Rural | 1.498 | 536 |  |
| `uv-r02` | Río Claro - Lo Cartagena (UV 2 rural) | Rural | 740 | 255 |  |
| `uv-r03` | Rinconada de Malambo (UV 3 rural) | Rural | 666 | 231 |  |
| `uv-r04` | La Chimba (UV 4 rural) | Rural | 4.705 | 1.634 |  |
| `uv-r05` | La Progresista (UV 5 rural) | Rural | 953 | 345 |  |
| `uv-r06` | El Cerrillo (UV 6 rural) | Rural | 1.001 | 373 |  |
| `uv-r07` | Lo de Lobo (UV 7 rural) | Rural | 2.098 | 723 |  |
| `uv-r08` | Apalta (UV 8 rural) | Rural | 1.371 | 452 |  |
| `uv-r09` | Pueblo Hundido - Los Gomeros (UV 9 rural) | Rural | 1.544 | 518 |  |
| `uv-r10` | Campo Lindo (UV 10 rural) | Rural | 2.981 | 982 |  |
| `uv-r11` | Camarico - Las Pataguas (UV 11 rural) | Rural | 410 | 140 |  |
| `uv-r12` | Chanqueahue (UV 12 rural) | Rural | 819 | 296 |  |

## Localidades del Censo

| Identificador | Nombre | Área | Población 2024 | Hogares | Aviso por poca población |
|---|---|---|---|---|---|
| `loc-rengo` | Rengo | Urbano | 42.283 | 14.949 |  |
| `loc-rosario` | Rosario | Urbano | 4.696 | 1.658 |  |
| `loc-esmeralda` | Esmeralda | Urbano | 3.579 | 1.198 |  |
| `loc-lo-de-lobo` | Lo de Lobo | Rural | 1.603 | 562 |  |
| `loc-malambo` | Malambo | Rural | 941 | 329 |  |
| `loc-los-gomeros` | Los Gomeros | Rural | 833 | 282 |  |
| `loc-cerrillos` | Cerrillos | Rural | 830 | 309 |  |
| `loc-chanqueahue` | Chanqueahue | Rural | 716 | 255 |  |
| `loc-popeta` | Popeta | Rural | 674 | 249 |  |
| `loc-los-choapinos` | Los Choapinos | Rural | 671 | 212 |  |
| `loc-cobil` | Cóbil | Rural | 668 | 239 |  |
| `loc-pueblo-hundido` | Pueblo Hundido | Rural | 661 | 217 |  |
| `loc-la-chimba` | La Chimba | Rural | 600 | 208 |  |
| `loc-lo-cartagena` | Lo Cartagena | Rural | 573 | 203 |  |
| `loc-el-retiro` | El Retiro | Rural | 384 | 125 |  |
| `loc-villa-las-hojas` | Villa las Hojas | Rural | 296 | 109 |  |
| `loc-el-sauce` | El Sauce | Rural | 230 | 79 |  |
| `loc-las-pataguas` | Las Pataguas | Rural | 216 | 77 |  |
| `loc-el-trebal-huilquio` | El Trebal Huilquío | Rural | 198 | 77 | Sí |
| `loc-san-jorge` | San Jorge | Rural | 192 | 67 | Sí |
| `loc-el-llano` | El Llano | Rural | 191 | 64 | Sí |
| `loc-los-cesares` | Los Césares | Rural | 186 | 57 | Sí |
| `loc-mendoza` | Mendoza | Rural | 184 | 54 | Sí |
| `loc-camarico` | Camarico | Rural | 183 | 63 | Sí |
| `loc-las-rosas` | Las Rosas | Rural | 167 | 52 | Sí |
| `loc-las-nieves` | Las Nieves | Rural | 127 | 40 | Sí |
| `loc-rosario-oriente` | Rosario Oriente | Rural | 117 | 43 | Sí |
| `loc-chapeton` | Chapetón | Rural | 115 | 39 | Sí |
| `loc-panquehue` | Panquehue | Rural | 109 | 31 | Sí |
| `loc-naicura` | Naicura | Rural | 97 | 33 | Sí |
| `loc-camino-a-malloa` | Camino a Malloa | Rural | 89 | 28 | Sí |
| `loc-el-delirio` | El Delirio | Rural | 81 | 29 | Sí |
| `loc-tipaume` | Tipaume | Rural | 66 | 24 | Sí |
| `loc-la-ariana` | La Ariana | Rural | 58 | 27 | Sí |
| `loc-panamericana` | Panamericana | Rural | 42 | 17 | Sí |
| `loc-rosario-poniente` | Rosario Poniente | Rural | 40 | 14 | Sí |
| `loc-el-peruano` | El Peruano | Rural | 34 | 14 | Sí |
| `loc-apalta` | Apalta | Rural | 24 | 12 | Sí |
| `loc-el-baluarte` | El Baluarte | Rural | 23 | 12 | Sí |
| `loc-el-placer` | El Placer | Rural | 15 | 5 | Sí |

La suma de las localidades y de las unidades vecinales es menor que la población comunal, 63.620, porque hay personas censadas fuera de ellas o en lugares que el INE no localiza.

No hay fotografías autorizadas de las localidades. Cada ficha usa como encabezado una imagen satelital con su ubicación.
