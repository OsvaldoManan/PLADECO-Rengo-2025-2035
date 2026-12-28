# Auditoría inicial

Portal PLADECO Rengo 2025-2035. Tercera etapa, versión 45.475, 28 de diciembre de 2026. Línea base: versión 45.474 (etiqueta `v45.474-base-etapa3`).

Se revisó el portal publicado (v45.474) antes de cambiarlo: archivos, rutas, mapas, datos, caché y presentación en pantalla. La etiqueta de git conserva ese estado.

## Lo que ya funcionaba y se conservó

El catálogo único de 21 unidades vecinales y 40 localidades, el tablero de las 225 acciones, la ficha de cada acción, el buscador con índice propio, el asistente, la maqueta 3D con 58 mapas, la consulta por dirección y las descargas.

## Problemas encontrados

| N.º | Problema | Evidencia | Gravedad |
|---|---|---|---|
| 1 | Los mapas aparecían muy abajo | En un computador de 1350 px, el mapa comunal partía a 921 px y la maqueta 3D a 1.716 px | Alta |
| 2 | No se conservaba el territorio elegido al cambiar de sección | Había que volver a elegirlo en cada herramienta | Alta |
| 3 | Los 58 mapas solo se veían dentro de la maqueta 3D | Sin galería, filtros, enlace propio ni versión liviana | Alta |
| 4 | Una localidad del Censo y una unidad vecinal con el mismo nombre daban cifras distintas sin explicación | Rosario: 4.696 personas como localidad y 5.168 como unidad vecinal | Alta |
| 5 | El buscador no explicaba por qué aparecía cada resultado | Consulta «Ciclovías en Rosario» | Media |
| 6 | Solo se comparaban dos territorios, con pocos indicadores | Comparador anterior | Media |
| 7 | No se podían generar informes con los datos del portal | Solo impresión de secciones | Media |
| 8 | La relación entre instituciones del plan no se podía explorar | La red anterior era una imagen fija de actores | Media |
| 9 | El menú del celular quedaba abierto al cambiar de vista desde un enlace | Capturas iniciales a 390 px | Media |
| 10 | Barras de herramientas con botones distintos según la sección | 43 secciones revisadas | Media |

El botón «Consultar avances», que el encargo describe apuntando al calendario, ya dirigía a `#avances/tablero` en la v45.474. Se verificó y se actualizó su descripción.

No había archivos `AGENTS.md` en el repositorio.
