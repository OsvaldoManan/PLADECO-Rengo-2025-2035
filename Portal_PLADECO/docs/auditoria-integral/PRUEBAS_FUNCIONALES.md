# Pruebas funcionales

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463.

Se ejecutaron en Chromium sin ventana, sobre un servidor local. No se probó en Firefox, en Safari ni en un teléfono físico, porque no había forma de automatizarlos en este equipo.

## Treinta comprobaciones

| N.º | Comprobación | Resultado |
|---|---|---|
| 1 | Carga inicial | Correcta, sin errores de consola |
| 2-3 | Navegación principal y submenús | Correcta |
| 4-5 | Rutas antiguas y nuevas | 204 probadas. Doce anclas de la portada llevan a la portada, como corresponde |
| 6 | Botones | Probados los de las vistas principales, no la totalidad |
| 7 | Enlaces | 386 enlaces internos y 115 archivos, ninguno roto. Los sitios externos no se revisaron |
| 8 | Buscador | Trece búsquedas con resultados pertinentes |
| 9 | Filtros | Eje 5 entrega 32 acciones; sin filtros, 225 |
| 10 | Gráficos | Sin lienzos vacíos en ocho secciones; el resto no se revisó uno por uno |
| 11 | Mapas | Capas de población, inversión y proyectos dibujan sin errores |
| 12 | Calculadoras | La territorial responde sin valores inválidos |
| 13-14 | Selección territorial y persistencia | Se mantiene al recargar |
| 15, 17 | Descargas y exportaciones | CSV de territorio y de acciones, correctos |
| 16 | Impresión | Una ficha pasó de 33 a 3 páginas |
| 18 | Asistente | Abre, responde con fuente y cierra con Escape |
| 19-20 | Accesibilidad y teclado | Ver [ACCESIBILIDAD.md](ACCESIBILIDAD.md) |
| 21-22 | Celular, vertical y horizontal | Sin desborde. En horizontal se revisaron siete vistas a 844 × 390 |
| 23-24 | Recarga e historial | Correctos |
| 25 | Actualización de caché | Simulado el paso de v45.467 a v45.468: la versión nueva queda activa antes de 5 segundos |
| 26 | Servicios externos caídos | El mapa muestra 44 figuras y no se cae |
| 27-28 | Datos incompletos y nulos | Sin reporte queda nulo, no 0 |
| 29 | 225 acciones | Todas únicas |
| 30 | Correspondencia de territorios | Los mismos 61 en los selectores; la calculadora usa las 21 unidades vecinales |

## Anchos

320, 360, 375, 390, 414, 430, 768, 1024, 1280, 1366, 1440 y 1920 px, sin desborde horizontal de la página. A 320 px la tabla de la matriz se desplaza dentro de su contenedor.

## Seis recorridos simulados

Son simulaciones automáticas. **No son estudios con usuarios reales** y no miden cuánto tardaría una persona.

| Recorrido | Resultado | Obstáculo encontrado y corregido |
|---|---|---|
| Vecino de Rosario | Completa: busca, abre su territorio, ve una acción, su responsable y su plazo, y puede compartir. Cinco toques | El buscador quedaba abierto al elegir un resultado |
| Dirigente vecinal | Completa: ve prioridades y propuestas, y descarga la ficha | Ninguno |
| Concejal | Completa: revisa el estado, filtra por dirección y año, y descarga | La impresión sacaba todas las pestañas |
| Investigador | Completa: busca, ve método y fuentes, descarga y cita | Ninguno |
| Persona mayor | Completa después de corregir | Texto grande, alto contraste y lectura fácil casi no tenían efecto |
| Celular con conexión limitada | Completa en la versión en texto: página de acciones de 22 KB, abierta en 0,8 s a 400 kbps simulados | La versión en texto no existía |

## Limitaciones

- No se probó la lectura completa de los PDF ni la maqueta 3D en un teléfono físico.
- La auditoría de los gráficos no fue uno por uno: falta comprobar que cada uno tenga interpretación, limitaciones y tabla alternativa.
- La revisión de ortografía y estilo no cubrió la totalidad de los textos del portal.
- La encuesta externa y los servicios de mapas dependen de terceros.
