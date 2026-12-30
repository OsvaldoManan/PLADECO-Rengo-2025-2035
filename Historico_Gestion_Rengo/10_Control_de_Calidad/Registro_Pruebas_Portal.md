# Registro de pruebas de la sección del portal

Fecha: 2026-12-29. Versión v45.480, sin publicar. Pruebas en un servidor local con un navegador automático. No se probó en teléfonos reales ni con lector de pantalla.

| Prueba | Resultado |
|---|---|
| Las 14 vistas abren a 1440 y a 390 píxeles, sin errores en la consola | Correcta |
| Ninguna vista se desborda hacia los lados | Correcta |
| La pestaña activa queda a la vista en pantalla angosta | Correcta |
| Cambio entre pesos de cada año y pesos de 2025 | Correcta |
| Descarga de un gráfico en CSV y PNG | Correcta |
| Filtro de proyectos y descarga en CSV y Excel | Correcta |
| Informe a pedido en PDF, Excel y CSV | Correcta |
| Mapa por localidad: selección y filtro de años | Correcta |
| Búsqueda en el texto, con y sin resultados | Correcta |
| Direcciones web con un año o tema inexistente | Correcta: muestran la vista general |
| Buscador general, asistente y ficha de Rosario | Correcta |
| Accesos desde portada, Cuenta pública, Finanzas, Documentos y Datos abiertos | Correcta |
| Cuenta pública: los gráficos anteriores se dibujan al abrir su bloque | Correcta |

## Fallos encontrados y corregidos

- La dirección web perdía la vista elegida.
- La tabla de cobertura mostraba vacías las filas pares.
- Los enlaces del panel de Cuenta pública tenían poco contraste.
- La novedad de la portada no aparecía, porque la lista se lee de `novedades.json`.
- Seis proyectos escolares indicaban en qué recinto hay cámaras o alarmas. Se quitó el lugar en el portal y en las descargas.

Las capturas están en `capturas/`.
