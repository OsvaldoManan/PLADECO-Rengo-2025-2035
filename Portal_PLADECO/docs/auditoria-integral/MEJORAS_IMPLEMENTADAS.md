# Mejoras implementadas

Portal PLADECO Rengo 2025-2035. Intervención v45.464 a v45.468, 27 de diciembre de 2026. Línea base: v45.463 (etiqueta `respaldo-v45.463`).

## Datos y seguimiento (v45.464)

- Un solo catálogo territorial, con 21 unidades vecinales y 40 localidades del Censo, alimenta mapas, tablas, selectores y calculadora. Los registros anteriores se conservan en `nucleo/registros-previos.js` y dentro del catálogo.
- «Mi territorio» tiene ficha propia por territorio, con enlace, descarga en CSV y grado de confianza del dato.
- Una acción sin reporte se muestra como «Sin reporte» y no entra en los promedios.
- Tablero «Avances del plan», con filtros por eje, objetivo, unidad, estado, plazo, año, financiamiento y territorio.
- Ficha de cada una de las 225 acciones, con enlace propio (`#accion/91`).
- Vistas «Estado del PLADECO» y «¿Qué pasó con las propuestas de la comunidad?».
- La calculadora ya no proyecta puntajes sin fuente. Hoy muestra los datos y las acciones que nombran el territorio.

## Portada, menú y rutas (v45.465)

- Portada: en la v45.469 se repuso la anterior por decisión del equipo, con la franja de la SUBDERE y las novedades primero, y después las visitas al portal.
- Menú de siete entradas, con las seis categorías numeradas y Participación junto a El PLADECO, ruta de ubicación y botón Volver.
- Barra inferior en el celular: Inicio, Mi territorio, Buscar, Avances y Menú.
- Las rutas anteriores siguen funcionando.

## Buscador y asistente (v45.466)

- Índice de territorios, acciones, obras, indicadores, secciones, documentos, espacios, preguntas y siglas.
- Entiende tildes, plurales, errores de tipeo y sinónimos, y cruza tema con lugar.
- El asistente responde con fuente, fecha, enlace y advertencia.

## Accesibilidad, celular y rendimiento (v45.467)

- Letra mínima de 13 px, ahorro de datos y aviso sin conexión.
- El reporte ciudadano prepara un correo que envía la propia persona. El boletín declara que la suscripción no está habilitada.
- Versión en texto de las acciones y los territorios (`texto/`), que los buscadores pueden leer.
- Barra al final de cada sección: compartir, copiar enlace, imprimir, informar un error y ver la metodología.
- La portada se dibuja antes y la página no se mueve al cargar.

## Correcciones de los recorridos (v45.468)

- El tamaño del texto agranda todo el contenido hasta 30 % y el alto contraste cambia toda la página.
- La lectura fácil funciona en las secciones con pestañas y suma seis resúmenes, en versión preliminar.
- Se imprime solo la sección abierta, con institución, enlace y fecha.
- Se retiraron afirmaciones de liderazgo sin respaldo publicado.
- Los botones de capas del mapa informan cuál está activo a los lectores de pantalla.

## Lo que no se tocó

No se renombraron los ejes ni se cambiaron los textos de las 225 acciones, las metas, las líneas base o la metodología de los indicadores. En esta intervención no se usaron los tableros de Claude Design.
