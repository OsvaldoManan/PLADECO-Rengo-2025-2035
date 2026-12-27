# Validación territorial

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463 (etiqueta `respaldo-v45.463`).

Se genera desde `nucleo/territorios.json`, versión 1, actualizado el 2026-12-27.

## Resultado

- 61 territorios: 21 unidades vecinales y 40 localidades censales.
- Localidades validadas con dos fuentes: 23. Pendientes: 17.
- Las 21 unidades vecinales están **por confirmar por la Municipalidad**: el diagnóstico de 2026 declara que la estructura está en actualización.
- Personas ubicadas dentro de algún límite: 63.167. Fuera de una unidad vecinal con nombre: 651.

Suma de las personas censadas en 2024 en las manzanas y entidades cuyo centro cae dentro del límite que publica el ministerio. Es un cálculo del portal, no una cifra oficial.

## Fuentes

- **Diagnóstico de unidades vecinales: 9 urbanas y 12 rurales**. Municipalidad de Rengo, SECPLAC (proceso PLADECO 2025-2035), 2026. Catastro de unidades vecinales y conjuntos habitacionales al 2 de abril de 2026. El propio documento indica que la estructura está en proceso de actualización.
- **Rectificación cartográfica, unidades vecinales 2026 (plano PLAD-UV-2026)**. Municipalidad de Rengo, SECPLAC, 2026. Abril de 2026, escala 1:270.000.
- **Unidades vecinales**. Ministerio de Desarrollo Social y Familia, servidas por el Ministerio de Vivienda y Urbanismo, sin año declarado. La fuente no indica la fecha del dato ni trae nombres. Descargada el 27 de diciembre de 2026.
- **Censo de Población y Vivienda 2024, base por manzana y entidad, y cartografía censal**. Instituto Nacional de Estadísticas (INE), 2024. 
- **Registros previos del portal, sin documento de respaldo identificado**. Portal PLADECO, sin año declarado. 

## Unidades vecinales

| Código | Nombre | Código del ministerio | Población calculada, Censo 2024 | Observación |
|---|---|---|---|---|
| UV 1 urbana | Valle del Claro Sur | 0001 | 7.722 |  |
| UV 2 urbana | Villa Deseada | 0002 | 3.932 |  |
| UV 3 urbana | Arturo Prat | 0003 | 5.111 |  |
| UV 4 urbana | La Isla | 0004 | 7.641 |  |
| UV 5 urbana | Juan Egenau | 0005 | 3.922 |  |
| UV 6 urbana | La Central | 0006 | 897 | El diagnóstico indica que esta unidad vecinal y sus juntas de vecinos no se encuentran activas. |
| UV 7 urbana | Carlos Condell | 0007 | 6.157 |  |
| UV 8 urbana | Capitán Benigno Román | 0008 | 3.180 |  |
| UV 9 urbana | Rosario (Manuel Francisco Correa) | 0009 | 5.168 | Pasó de rural a urbana en la estructura 2026; corresponde a la antigua UV rural 8. |
| UV 1 rural | Villa del Cóbil | 001R | 1.498 |  |
| UV 2 rural | Río Claro - Lo Cartagena | 002R | 740 |  |
| UV 3 rural | Rinconada de Malambo | 003R | 666 |  |
| UV 4 rural | La Chimba | 004R | 4.705 |  |
| UV 5 rural | La Progresista | 005R | 953 |  |
| UV 6 rural | El Cerrillo | 006R | 1.001 |  |
| UV 7 rural | Lo de Lobo | 007R | 2.098 |  |
| UV 8 rural | Apalta | 009R | 1.371 | El plano de abril de 2026 la numera como rural 9; el diagnóstico la renumera como rural 8. |
| UV 9 rural | Pueblo Hundido - Los Gomeros | 010R | 1.544 | El plano la numera como rural 10; el diagnóstico, como rural 9. |
| UV 10 rural | Campo Lindo | 011R | 2.981 | El plano la numera como rural 11; el diagnóstico, como rural 10. Reúne parte de la antigua UV Esmeralda. |
| UV 11 rural | Camarico - Las Pataguas | 012R | 410 | El plano la numera como rural 12 y la llama «Camarico»; el diagnóstico, como rural 11, «Camarico - Las Pataguas». |
| UV 12 rural | Chanqueahue | 013R | 819 | El plano la numera como rural 13; el diagnóstico, como rural 12. |

## Localidades cuya unidad vecinal no coincide entre fuentes

| Localidad | Unidad según el diagnóstico | Unidad por superposición |
|---|---|---|
| Malambo | Rinconada de Malambo | Rinconada de Malambo (003R), 57 %; Valle del Claro Sur (0001), 40 % |
| El Retiro | Apalta | Rosario (Manuel Francisco Correa) (0009), 73 %; Apalta (009R), 27 % |
| El Trebal Huilquío | No la nombra | El Cerrillo (006R), 100 % |
| Los Césares | Lo de Lobo | La Chimba (004R), 100 % |
| Camarico | Camarico - Las Pataguas | polígono sin nombre (0012), 93 %; Camarico - Las Pataguas (012R), 7 % |
| Rosario Oriente | No la nombra | Rosario (Manuel Francisco Correa) (0009), 100 % |
| Chapetón | No la nombra | Carlos Condell (0007), 100 % |
| Panquehue | No la nombra | Camarico - Las Pataguas (012R), 100 % |
| Camino a Malloa | No la nombra | Carlos Condell (0007), 100 % |
| El Delirio | Campo Lindo | polígono sin nombre (0011), 100 % |
| Tipaume | Lo de Lobo | Chanqueahue (013R), 80 %; El Cerrillo (006R), 20 % |
| La Ariana | Lo de Lobo | La Chimba (004R), 100 % |
| Panamericana | No la nombra | Villa del Cóbil (001R), 100 % |
| Rosario Poniente | No la nombra | Pueblo Hundido - Los Gomeros (010R), 100 % |
| El Peruano | No la nombra | La Chimba (004R), 100 % |
| El Baluarte | No la nombra | La Progresista (005R), 100 % |
| El Placer | No la nombra | Valle del Claro Sur (0001), 100 % |

## Coordenadas corregidas

- Esmeralda: El punto que mostraba el mapa estaba a 1,08 km del centro de la población censada en 2024. Se usa el del Censo.
- Los Gomeros: El punto que mostraba el mapa estaba a 1,39 km del centro de la población censada en 2024. Se usa el del Censo.
- Chanqueahue: El punto que mostraba el mapa estaba a 2,5 km del centro de la población censada en 2024. Se usa el del Censo.
- Popeta: El punto que mostraba el mapa estaba a 1,14 km del centro de la población censada en 2024. Se usa el del Censo.
- Camarico: El punto que mostraba el mapa estaba a 6,87 km del centro de la población censada en 2024. Se usa el del Censo.
- Chapetón: El punto que mostraba el mapa estaba a 3,33 km del centro de la población censada en 2024. Se usa el del Censo.
- Naicura: El punto que mostraba el mapa estaba a 1,25 km del centro de la población censada en 2024. Se usa el del Censo.
- La Ariana: El punto que mostraba el mapa estaba a 3,37 km del centro de la población censada en 2024. Se usa el del Censo.
- Apalta: El punto que mostraba el mapa estaba a 1,98 km del centro de la población censada en 2024. Se usa el del Censo.
- El Placer: El punto que mostraba el mapa estaba a 3,68 km del centro de la población censada en 2024. Se usa el del Censo.

## Códigos que nombraban lugares distintos

| Código | Diferencia |
|---|---|
| UV-1 | El mapa la llamaba «Rengo Centro» y la calculadora «Centro Histórico». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-2 | El mapa la llamaba «Rengo Norte» y la calculadora «Aída Oteíza». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-3 | El mapa la llamaba «Rengo Sur» y la calculadora «Lautaro Norte». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-4 | El mapa la llamaba «Rengo Oriente» y la calculadora «Villa España». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-5 | El mapa la llamaba «Rengo Poniente» y la calculadora «Las Flores». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-6 | El mapa la llamaba «Rosario Centro» y la calculadora «Casas del Valle». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-7 | El mapa la llamaba «Rosario Poniente» y la calculadora «Esmeralda». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-8 | El mapa la llamaba «Rienci Valencia» y la calculadora «Carlos Isamit». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-9 | El mapa la llamaba «El Rodeo» y la calculadora «Pte. Yamada / Expansión Sur». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-10 | El mapa la llamaba «Apalta» y la calculadora «Rosario Urbano». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-11 | El mapa la llamaba «Chanqueahue» y la calculadora «Rosario Oriente». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-12 | El mapa la llamaba «Cobil» y la calculadora «Rosario Poniente». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-13 | El mapa la llamaba «Esmeralda» y la calculadora «Popeta». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-14 | El mapa la llamaba «La Chimba» y la calculadora «El Trebal Huilquío». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-15 | El mapa la llamaba «Las Pataguas» y la calculadora «Las Nieves». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-16 | El mapa la llamaba «Lo Cartagena» y la calculadora «La Chimba». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-17 | El mapa la llamaba «Lo de Lobo» y la calculadora «Las Pataguas». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-18 | El mapa la llamaba «Los Choapinos» y la calculadora «Lo de Lobo». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-19 | El mapa la llamaba «Los Gomeros» y la calculadora «Cerrillos». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-20 | El mapa la llamaba «Malambo» y la calculadora «Pueblo Hundido». Ninguno de los dos es el nombre del diagnóstico municipal. |
| UV-21 | El mapa la llamaba «Naicura» y la calculadora «Camarico / Chapetón». Ninguno de los dos es el nombre del diagnóstico municipal. |

## Polígonos sin nombre municipal

- Código 0011 del ministerio: El ministerio publica este polígono (5,85 km², 308 personas censadas en 2024), pero el plano y el diagnóstico municipal de 2026 no tienen una unidad vecinal con ese código.
- Código 0012 del ministerio: El ministerio publica este polígono (7,84 km², 343 personas censadas en 2024), pero el plano y el diagnóstico municipal de 2026 no tienen una unidad vecinal con ese código.

## Antecedentes pendientes

- Acto administrativo que fije las 21 unidades vecinales y sus límites.
- Numeración definitiva de las unidades rurales 8 a 12, que el plano numera de 9 a 13.
- Significado de los códigos 0011 y 0012 del ministerio.
- Campo de localización en cada una de las 225 acciones. Hoy el portal solo relaciona una acción con un territorio cuando el texto lo nombra.
