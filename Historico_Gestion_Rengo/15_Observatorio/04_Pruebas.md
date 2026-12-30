# Pruebas y rendimiento

Fecha: 2026-12-30. Versión v45.481, sin publicar. Se usó un servidor local y Chrome automático. No se probó en teléfonos reales, con lector de pantalla ni con personas.

## Los datos no cambiaron

Comparación con v45.480: 33 documentos, 11.377 datos, 1.732 proyectos, 623 programas y 75 series. Los identificadores de los proyectos son los mismos y no hay valores distintos.

## Los once casos del encargo

| Caso | Resultado |
|---|---|
| 1. Elegir Rosario en el portal y entrar al histórico | Correcto. Se conserva y muestra 115 proyectos |
| 2. Buscar Rosario en proyectos y pasar al mapa | Correcto. Lista, mapa y Excel dan 115. Explica que 90 lo nombran y 25 se ubican por escuela, centro de salud o sector |
| 3. DIDECO 2016 a 2025, ayudas sociales | Correcto. 78 datos, con enlace a la página del original, y Excel con los mismos 78 |
| 4. Año 2012 | Correcto. Dice que no se encontró la cuenta y que 19 cifras vienen de otras |
| 5. Comparar 2011 y 2025 | Correcto. 27 indicadores comparables, 48 excluidos con su motivo, valores de cada año y sin inflación |
| 6. Eje 1 sin lo pendiente | Correcto. De 3.622 a 658 datos, y de 428 a 245 proyectos. Cambian los resultados, el gráfico y el Excel |
| 7. Abrir una cuenta, buscar en ella y llegar a la página | Correcto con un límite: el PDF se abre en el sitio municipal, no dentro del portal |
| 8. Informe por dirección y por localidad | Correcto. DIDECO: 19 páginas. Rosario: 9 páginas y 102 proyectos de 2010 a 2025. Los otros 13 solo están en la cuenta de 2007 |
| 9. Abrir el enlace de una consulta en otra pestaña | Correcto. Mismo resultado, y «Atrás» devuelve el filtro |
| 10. Teléfono y teclado | Correcto en las condiciones de prueba |
| 11. Las demás secciones del portal | Correcto. Las 57 secciones abren sin errores |

## Pantallas y accesibilidad

- 38 vistas a 1440 y a 390 píxeles, sin errores ni desborde.
- 20 vistas a 320, 360, 430 y 768 píxeles, sin desborde.
- El foco se ve en los 26 primeros elementos recorridos con teclado. Los filtros se abren con Enter y el año cambia con las flechas.
- 22 vistas sin textos bajo el contraste mínimo, salvo el crédito «OpenStreetMap» del mapa (4,47 frente a 4,5).
- Se buscaron RUT, correos y domicilios en los datos publicados: no hay. Los proyectos de cámaras y alarmas no indican lugar.

## Rendimiento

Teléfono simulado: procesador cuatro veces más lento y conexión de 1,6 Mbps. Es una medición local, no de Lighthouse.

| Portada del observatorio | v45.480 | v45.481 |
|---|---|---|
| Datos descargados, teléfono | 473 KB | 293 KB |
| Datos descargados, computador | 473 KB | 519 KB |
| Desplazamiento de la página, teléfono | 0,58 | 0,02 |
| Desplazamiento de la página, computador | 0,41 | 0,00 |
| Elemento principal visible, teléfono | 1,6 s | 1,5 s |
| Elemento principal visible, computador | 0,8 s | 2,5 s |

En el computador el elemento principal tarda más, porque ahora es la fotografía del encabezado. El texto aparece antes que ella.

Las cinco vistas medidas en el teléfono simulado (proyectos, un año, búsqueda, mapa y gráficos) abren en menos de medio segundo.

Las capturas y la comparación con la versión anterior están en `capturas/`.
