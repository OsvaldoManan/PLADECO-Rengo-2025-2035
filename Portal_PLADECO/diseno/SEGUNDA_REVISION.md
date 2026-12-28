# Segunda y tercera revisión visual · v45.473 · 28 de diciembre de 2026

Se revisaron las 43 vistas del portal a 1366 y 390 px con capturas. Se corrigió, se volvió a capturar y se hizo una tercera revisión de lo que seguía fallando. No cambian cifras, textos, fuentes, mapas ni enlaces. No se usaron tableros de Claude Design.

## Errores de lectura corregidos

| Dónde | Qué pasaba | Qué se hizo |
|---|---|---|
| Más de diez tablas en celular (avances, seguridad, población, región y ODS, tránsito, espacios públicos y otras) | Los encabezados no coincidían con sus columnas | Encabezado y cuerpo comparten el mismo ancho |
| Gráficos de población, niñez, gestión y ODS en celular | A veces la tarjeta cortaba el gráfico | La tarjeta crece con el gráfico |
| Volumen de respuestas por dirección | Se leía un nombre de cada dos | Se ven las 23 direcciones |
| Gráficos con nombres largos en celular | «Imprudencia del conductor» y otros salían cortados | El nombre se parte en líneas |
| Calendario | Los últimos meses quedaban fuera de la pantalla | El período completo cabe a lo ancho |
| FODA | Había que desplazarse dentro de cada lista | Los 80 elementos están a la vista |
| Estrategia energética en celular | La imagen del mapa llenaba un tercio del recuadro | La imagen llena el recuadro |
| Tránsito, etiqueta de plazo | Contraste 4,2:1 | Color más oscuro |

## Las 25 preguntas

| N.º | Pregunta | Resultado |
|---|---|---|
| 1, 3, 13 | Composición, prioridad y contenido temprano | Encabezados más cortos. En Documentos, las descargas van primero y el registro de versiones al final |
| 2, 5 | Elementos improvisados e identidad territorial | Fotos y relieve de Rengo sin cambios. Quedan franjas grises en algunas fotos de la galería |
| 4, 16 | Gráficos e información técnica | Un color cuando el nombre ya está en el eje, y datos en tabla. Las escalas de niñez se unificaron en v45.474 |
| 6, 11, 23 | Exceso de tarjetas y ruido | Tarjetas dentro de tarjetas: de 135 a 98. Bordes decorativos neutros |
| 7, 8, 18 | Espacios, títulos y alineación | Filas sin tarjetas sueltas en las grillas de cifras. Títulos de tarjeta a 18 px |
| 9, 24 | Color y coherencia entre capítulos | Mismo encabezado, tarjeta y nota en todas las secciones. Los avisos de diagnóstico institucional se unificaron en v45.474 |
| 10, 19, 25 | Aspecto profesional | Criterio de diseño aplicado. Falta el juicio de personas externas |
| 12 | Elementos interactivos | Enlaces en color y subrayados, botones de descarga con borde |
| 14, 20 | Celular y equipos de gama media | Revisado a 390 px y con red lenta simulada. No se probó en teléfonos físicos |
| 15 | Identidad de Rengo | Logos oficiales sin cambios. El de Municipalidad Turística se ve más grande en celular |
| 17 | Secciones anticuadas | Ficha comunal, espacios públicos y bienestar pasan al estilo común |
| 21 | Advertencias metodológicas | Siguen a la vista, con el mismo texto |
| 22 | Animaciones | Sin animaciones nuevas |

## Contenido movido u oculto en pantalla

Nada se borró del archivo.

- El registro de versiones pasó al final de Documentos y sus meses parten cerrados.
- Las notas de método de Espacios públicos pasaron de la cabecera al bloque siguiente.
- Se ocultan los anillos de Bienestar que repetían las cifras de la fila superior, la navegación de capítulo que repetía «Anterior» y «Siguiente», y las síntesis de capítulo con un solo elemento.

## Medición

| Medida (43 vistas a 1366 px) | v45.472 | v45.473 |
|---|---|---|
| Alto total | 319.091 px | 285.929 px |
| Documentos | 26.441 px | 9.803 px |
| Tarjetas dentro de tarjetas | 135 | 98 |

| Prueba | Resultado |
|---|---|
| Enlaces, archivos y rutas | 385, 115 y 203 probados, 0 rotos |
| Acciones, filtros, historial, territorio e impresión | Correctos |
| Ancho de 320 a 1920 px (seis anchos) | Sin desborde |
| Texto agrandado y alto contraste | Sin desborde, textos medidos sobre 4,5:1 |
| Contraste 7:1 en alto contraste | Se cumple salvo en una etiqueta de la ficha de Rosario |
| Carga con red móvil lenta simulada | 5,0 a 5,2 s, similar a la medición anterior (4,9 s) |

## Pendiente

- Probar en teléfonos físicos, Safari, Firefox y lectores de pantalla.
- Bajar la carga en celular exige separar el código de `index.html`.

Comparaciones: `capturas/segunda-revision-escritorio.webp` y `capturas/segunda-revision-celular.webp`. Reglas nuevas: `fuente/6-segunda-revision.css`.

## Cierre de pendientes (v45.474, 28-12-2026)

- «Qué es el PLADECO»: artículos de la ley en tres columnas, metodología en una fila y las cuatro orientaciones junto al párrafo que las explica. El aro del diagrama quedó completo en el celular.
- Diagnóstico institucional y niñez: tarjetas neutras y un solo color de barra. El rojo queda en los dos avisos principales y en la cifra del 100 %.
- Citas de funcionarios: íconos del portal en vez de emojis y un solo estilo de filtro.
- Quedan con color propio los temas de la red de direcciones, porque ahí el color identifica cada tema.

Reglas: `fuente/7-que-es.css`.
